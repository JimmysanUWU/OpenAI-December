#!/usr/bin/env python3
"""Audit of the EMW paper's hard-coded references into the price paper
("Simultaneous adelic comparison and ATG", cited as [Prices]).

EMW does not use cross-document labels: its preamble has a table
\\Plocator{label}{Kind}{Number} and every citation \\Plab/\\Pfull prints
the stored kind and number.  A stale table would silently send the reader
(and the logic) to the wrong statement.  This script recomputes the number
and kind of every label from the price paper's own source (one shared
theorem counter per section, equations per section, subsections), checks
each against the table, and cross-checks numbers against the named
destinations in the price paper's PDF.  It also lists every \\Plab/\\Pfull
use in EMW that has no table entry.

Usage: python3 emw_prices_locator_audit.py CITING_main.tex TARGET_main.tex [TARGET.pdf] [PREFIX]
PREFIX (default P) selects \\locator{PREFIX}{..}{..}{..} tables (Beal, Height papers);
EMW's own \\Plocator{..}{..}{..} table is always read when PREFIX is P.
Uses are \\PREFIXlab / \\PREFIXfull.
"""
import re, sys

emw = open(sys.argv[1]).read()
sac = open(sys.argv[2]).read()

PFX = sys.argv[4] if len(sys.argv) > 4 else 'P'
loc = {}
if PFX == 'P':
    loc.update({m.group(1): (m.group(2), m.group(3)) for m in
                re.finditer(r'\\Plocator\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}', emw)})
loc.update({m.group(1): (m.group(2), m.group(3)) for m in
            re.finditer(r'\\locator\{' + PFX + r'\}\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}', emw)})
uses = set(re.findall(r'\\' + PFX + r'(?:lab|full)\{([^}]*)\}', emw))

thm_kinds = {'theorem': 'Theorem', 'lemma': 'Lemma', 'proposition': 'Proposition',
             'corollary': 'Corollary', 'definition': 'Definition', 'example': 'Example',
             'remark': 'Remark'}
# extra theorem-like envs sharing the counter
for m in re.finditer(r'\\newtheorem\{(\w+)\}\[theorem\]\{([^}]*)\}', sac):
    thm_kinds[m.group(1)] = m.group(2)
for m in re.finditer(r'\\newtheorem\{(\w+)\}\{([^}]*)\}\[section\]', sac):
    thm_kinds[m.group(1)] = m.group(2)
eq_envs = ('equation', 'align', 'gather', 'multline', 'eqnarray')

# strip comments
lines = []
for l in sac.split('\n'):
    out, i = [], 0
    while i < len(l):
        if l[i] == '\\' and i + 1 < len(l):
            out.append(l[i:i + 2]); i += 2; continue
        if l[i] == '%':
            break
        out.append(l[i]); i += 1
    lines.append(''.join(out))
src = '\n'.join(lines)

tok = re.compile(r'\\(section|subsection)(\*?)\{|\\begin\{(\w+\*?)\}|\\end\{(\w+\*?)\}|\\label\{([^}]*)\}|\\\\|\\(nonumber|notag)\b|\\tag\{|\\appendix\b')
sec = 0; sub = 0; thm = 0; eqn = 0; fig = 0; tab = 0
appendix = False
stack = []  # (env, kind, current number string or None, line_numbered flag)
lab = {}
cur_eq_line_labeled = False
for m in tok.finditer(src):
    s = m.group(0)
    if m.group(1):
        if m.group(2) == '*':
            continue
        if m.group(1) == 'section':
            sec += 1; sub = 0; thm = 0; eqn = 0; fig = 0; tab = 0
            stack_target = ('Section', str(sec))
        else:
            sub += 1
            stack_target = ('Section', '%d.%d' % (sec, sub))
        last_heading = stack_target
        stack.append(('__heading__', stack_target))
        continue
    if m.group(3):
        env = m.group(3)
        base = env.rstrip('*')
        if base in thm_kinds and not env.endswith('*'):
            thm += 1
            stack.append((env, (thm_kinds[base], '%d.%d' % (sec, thm))))
        elif base == 'figure':
            fig += 1
            stack.append((env, ('Figure', '%d.%d' % (sec, fig))))
        elif base == 'table':
            tab += 1
            stack.append((env, ('Table', '%d.%d' % (sec, tab))))
        elif base in eq_envs and not env.endswith('*'):
            eqn += 1
            stack.append((env, ('Equation', '%d.%d' % (sec, eqn)), 'eqline'))
        else:
            stack.append((env, None))
        continue
    if m.group(4):
        env = m.group(4)
        # pop to matching env
        while stack and stack[-1][0] == '__heading__':
            stack.pop()
        if stack and stack[-1][0] == env:
            stack.pop()
        continue
    if m.group(5) is not None:
        name = m.group(5)
        # innermost numbered context
        target = None
        for fr in reversed(stack):
            if fr[1] is not None:
                target = fr[1]; break
        lab[name] = target
        continue
    if s == '\\\\':
        # new line in a multi-line equation env
        if stack and len(stack[-1]) == 3 and stack[-1][0].rstrip('*') in ('align', 'gather', 'eqnarray'):
            eqn += 1
            stack[-1] = (stack[-1][0], ('Equation', '%d.%d' % (sec, eqn)), 'eqline')
        continue
    if m.group(6):
        if stack and len(stack[-1]) == 3:
            # this line is unnumbered: give back the number
            eqn -= 1
            stack[-1] = (stack[-1][0], None, 'eqline')
        continue

ok = True
kind_alias = {'Equation': ('Equation', 'Eq.', 'equation'), 'Section': ('Section', 'Sections', '\\S')}
bad = []
for k in sorted(loc):
    kind, num = loc[k]
    t = lab.get(k)
    if t is None:
        bad.append((k, kind, num, 'label not found in price paper'))
        continue
    tk, tn = t
    num_ok = (tn == num.strip('()'))
    kind_ok = (tk == kind) or (tk in kind_alias and kind in kind_alias[tk]) or (kind == '' )
    if not (num_ok and kind_ok):
        bad.append((k, kind, num, 'price paper has %s %s' % (tk, tn)))
missing = sorted(uses - set(loc))
print('locator entries:', len(loc), ' labels used in EMW:', len(uses))
print('used without entry:', missing)
print('entries never used:', sorted(set(loc) - uses))
for b in bad:
    print('MISMATCH', *b)
if len(sys.argv) > 3 and sys.argv[3].endswith('.pdf'):
    import pypdf
    r = pypdf.PdfReader(sys.argv[3])
    names = set(r.named_destinations)
    nmiss = []
    for k, (kind, num) in loc.items():
        n = num.strip('()')
        if kind in ('Section',):
            cand = ['section.%s' % n, 'subsection.%s' % n]
        elif kind in ('Equation',):
            cand = ['equation.%s' % n]
        elif kind == 'Figure':
            cand = ['figure.%s' % n]
        else:
            cand = ['theorem.%s' % n]
        if not any(c in names for c in cand):
            nmiss.append((k, kind, num))
    print('PDF destinations missing for:', nmiss)
print('RESULT:', 'PASS' if not bad and not missing else 'CHECK')

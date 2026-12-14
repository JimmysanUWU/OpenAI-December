"""Round 163 (C): cross-paper term audit.
Lists every term introduced with \\emph{...} in a defining sentence ("call", "we say", "define",
"A \\emph{X} is", ...) and prints, for terms defined in two or more papers, one defining
passage per paper, for reading by hand (HUNT round 163).
Usage: python3 -I term_audit.py <preprints root>
"""
import re, sys, os, collections
root = sys.argv[1]
DEF = re.compile(r'(call|called|we say|is said|define|denote|\\emph\{[^}]*\}\s+(is|are|means|if)|A \\emph|An \\emph|The \\emph)', re.I)
terms = collections.defaultdict(list)
for d in sorted(os.listdir(root)):
    p = os.path.join(root, d, 'build', 'main.tex')
    if not os.path.exists(p): continue
    lines = open(p, errors='replace').read().split('\n')
    text = '\n'.join(lines)
    # split into sentences roughly with line numbers
    for i, l in enumerate(lines):
        for m in re.finditer(r'\\emph\{([^{}]{2,60})\}', l):
            ctx = ' '.join(lines[max(0,i-1):i+2])
            if not DEF.search(ctx): continue
            t = re.sub(r'\s+', ' ', m.group(1).strip().lower())
            t = re.sub(r'(ies)$', 'y', t); t = re.sub(r'(?<!s)s$', '', t)
            if len(t) < 4 or '$' in t or '\\(' in t: continue
            terms[t].append((d[:30], i+1, ctx.strip()[:260]))
multi = {t: v for t, v in terms.items() if len({x[0] for x in v}) >= 2}
print('terms defined', len(terms), 'in two or more papers', len(multi))
for t in sorted(multi):
    print('###', t)
    seen = set()
    for d, n, c in multi[t]:
        if (d) in seen: continue
        seen.add(d); print('  ', d, n, '|', c)

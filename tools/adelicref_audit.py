"""Round 164 (C): the Monodromy paper's 242 direct links into the AC paper (macro \\AdelicRef).
These links are not \\cite commands, so round 7's citeall.py and the round 161/162 audits did not
see them. The script
 1. reads the named destinations of AC's paper.pdf (raw and Flate-decoded streams; nothing executed),
 2. checks that every link target exists there and that its displayed label matches the anchor
    (subsubsection H.3.1 <-> H3a, theorem B.13 <-> B.13),
 3. checks that the word before each link (Theorem, Lemma, ...) matches the anchor's kind,
 4. lists the numbered links whose five-line context mentions uniformity, limits, order of choices
    or hypotheses, with the AC statement from the PDF text, for reading by hand (HUNT round 164).
5. checks the 13 equation links (\\AdelicEq): anchors exist and their order matches the tag order.
Usage: python3 -I adelicref_audit.py <preprints root> <pdf text dir> [--list]
"""
import re, sys, os, zlib, glob
root, txt = sys.argv[1], sys.argv[2]
ac = glob.glob(os.path.join(root, 'Adelic-comparison*'))[0]
mono = glob.glob(os.path.join(root, 'Monodromy-and-algebraic*'))[0]
data = open(os.path.join(ac, 'paper.pdf'), 'rb').read()
chunks = [data]
for m in re.finditer(rb'stream\r?\n', data):
    s = m.end(); e = data.find(b'endstream', s)
    try: chunks.append(zlib.decompressobj().decompress(data[s:e]))
    except Exception: pass
pat = re.compile(rb'\(((?:section|subsection|subsubsection|theorem|lemma|proposition|corollary|definition|table)\.[A-Za-z0-9.\-]+)\)')
dests = {m.group(1).decode() for c in chunks for m in pat.finditer(c)}
tex = open(os.path.join(mono, 'build', 'main.tex')).read(); lines = tex.split('\n')
pairs = [p for p in re.findall(r'\\AdelicRef\{([^}]*)\}\{([^}]*)\}', tex) if p[0] != '#1']
missing, mism = [], []
for d, t in set(pairs):
    if d not in dests: missing.append(d)
    num = d.split('technical.')[-1] if 'technical' in d else d.split('.', 1)[1]
    p = num.split('.')
    exp = {'subsubsection': lambda: p[0] + p[1] + 'abcdefghij'[int(p[2]) - 1],
           'subsection': lambda: p[0] + p[1], 'section': lambda: p[0]}.get(d.split('.')[0], lambda: num)()
    if t != exp: mism.append((d, t, exp))
kinds = []
for m in re.finditer(r'(\w+)[~\s]*\\AdelicRef\{([a-z]+)\.[^}]*\}', tex):
    w = m.group(1).lower().rstrip('s'); k = m.group(2)
    if w in ('theorem', 'lemma', 'proposition', 'corollary', 'definition') and w != k: kinds.append((w, k))
print('links', len(pairs), 'distinct targets', len(set(pairs)), 'AC anchors', len(dests))
print('missing targets', missing); print('label mismatches', mism); print('kind mismatches', kinds)
assert not missing and not mism and not kinds
ams = {m.group(1).decode() for c in chunks for m in re.finditer(rb'\((AMS\.\d+)\)', c)}
eqs = sorted(set(re.findall(r'\\AdelicEq\{(AMS\.\d+)\}\{([A-H])(\d+)\}', tex)), key=lambda e: int(e[0].split('.')[1]))
tags = [(e[1], int(e[2])) for e in eqs]
print('equation links', len(eqs), 'missing', [e for e in eqs if e[0] not in ams], 'anchor order matches tag order', tags == sorted(tags))
assert all(e[0] in ams for e in eqs) and tags == sorted(tags)
RX = {'uniform': r'uniform|independent of|does not depend|free of', 'limit': r'\\lim|limit|\\to\\infty|tends? to',
      'order': r'first (fix|choose|take)|then (choose|take)|after fixing|before (choosing|fixing)|order of',
      'hyp': r'hypothes|satisf|assumption|applies (to|since|because|here)|as required|in place of|replac'}
t = open(glob.glob(os.path.join(txt, 'Adelic*.txt'))[0], errors='ignore').read()
sites = []
for i, l in enumerate(lines):
    for m in re.finditer(r'\\AdelicRef\{(theorem|lemma|proposition|corollary)\.technical\.([^}]*)\}', l):
        ctx = ' '.join(lines[max(0, i - 2): i + 3])
        ws = [w for w, r in RX.items() if re.search(r, ctx, re.I)]
        if ws: sites.append((i + 1, m.group(1), m.group(2), ws))
n_num = len(re.findall(r'\\AdelicRef\{(?:theorem|lemma|proposition|corollary)\.', tex))
print('numbered links', n_num, 'with a quantifier, limit, order or hypothesis word nearby', len(sites))
for s in sites:
    print('  L%d %s %s %s' % s)
    if '--list' in sys.argv:
        mm = re.search(s[1].capitalize() + r' ' + re.escape(s[2]) + r'\b', t)
        print('     AC:', re.sub(r'\s+', ' ', t[mm.start(): mm.start() + 400]) if mm else '??')
print('ALL PASS')

"""Round 161: are cited results used with stronger quantifiers than they state?
For every citation of a numbered theorem, lemma, proposition or corollary between release
papers, compare the citing passage with the cited statement (taken from the PDF text of the
cited paper). Flag a citation when the citing passage claims uniformity, independence of a
parameter, effectivity or an explicit constant, and the cited statement has no word of the
same kind. Flags are for reading by hand, not verdicts.
Usage: python3 -I quantifier_audit.py <preprints root> <pdf text dir>
"""
import re, os, sys
root, txt = sys.argv[1], sys.argv[2]
N = r'([A-Z]\.\d+|\d+\.\d+)'
STRONG = {
    'uniform': re.compile(r'\buniform', re.I),
    'independent': re.compile(r'independent(ly)? of|does not depend|do not depend|free of', re.I),
    'effective': re.compile(r'\beffective|\bexplicit|computable', re.I),
}
SUPPORT = {
    'uniform': re.compile(r'uniform|depend\w* only on|absolute constant|for (all|every)|independent', re.I),
    'independent': re.compile(r'independent|depend\w* only on|absolute|uniform|does not depend|for (all|every)', re.I),
    'effective': re.compile(r'effective|explicit|computable|\bC\s*=|\d', re.I),
}
def statement(t, kind, num):
    m = re.search(re.escape(kind) + r' ' + re.escape(num) + r'\s*(\([^)]{0,90}\))?\.', t)
    if not m: return None
    s = t[m.end(): m.end() + 1500]
    e = re.search(r'\bProof\b', s)
    return s[: e.start()] if e else s
flags = []; tot = 0; strong_sites = []
for d in sorted(os.listdir(root)):
    f = os.path.join(root, d, 'build', 'main.tex')
    if not os.path.exists(f): continue
    tex = open(f, errors='ignore').read(); lines = tex.split('\n')
    keys = {}
    for m in re.finditer(r'\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}(.{0,600})', tex, re.S):
        mm = re.search(r'preprints/([^/}]+)/paper\.pdf', m.group(2))
        if mm and os.path.exists(os.path.join(txt, mm.group(1) + '.txt')): keys[m.group(1)] = mm.group(1)
    for key, tgt in keys.items():
        t = open(os.path.join(txt, tgt + '.txt'), errors='ignore').read()
        for i, l in enumerate(lines):
            for cm in re.finditer(r'\\cite[pt]?\[([^\]]*)\]\{([^}]*)\}', l):
                if key not in [k.strip() for k in cm.group(2).split(',')]: continue
                loc = cm.group(1).replace('Lemmas', 'Lemma').replace('Theorems', 'Theorem').replace('Propositions', 'Proposition').replace('Corollaries', 'Corollary')
                last = None
                for kind, num in re.findall(r'(Theorem|Lemma|Proposition|Corollary|Section|Definition|Remark|equation)?~?\s?' + N, loc):
                    if kind: last = kind
                    if last not in ('Theorem', 'Lemma', 'Proposition', 'Corollary'): continue
                    tot += 1
                    ctx = ' '.join(lines[max(0, i - 2): i + 3])
                    st = statement(t, last, num)
                    if st is None: continue
                    for w, rx in STRONG.items():
                        if rx.search(ctx): strong_sites.append((d[:30], i + 1, tgt[:25], last, num, w))
                        if rx.search(ctx) and not SUPPORT[w].search(st):
                            flags.append((d[:30], i + 1, tgt[:25], last, num, w))
print('numbered cross-paper citations', tot, 'flags', len(flags))
for fl in flags: print('FLAG', fl)
print('citing passages with a strong word (all read by hand):', len(strong_sites))
for x in strong_sites: print('  ', x)

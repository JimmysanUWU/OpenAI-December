"""Round 162: limits and order of choices at paper boundaries.
For every numbered cross-paper citation, list the citing passages (five lines) that take a
limit or fix an order of choices, together with whether the cited statement (from the PDF
text of the cited paper) speaks of limits, largeness or dependence. All listed passages are
read by hand; the flags only mark the ones whose cited statement has no such word.
Usage: python3 -I limit_order_audit.py <preprints root> <pdf text dir>
"""
import re, os, sys
root, txt = sys.argv[1], sys.argv[2]
N = r'([A-Z]\.\d+|\d+\.\d+)'
STRONG = {
    'limit': re.compile(r'\\lim|limit|\\to\\infty|tends? to|as \$\w+\\to', re.I),
    'order': re.compile(r'first (fix|choose|take)|then (choose|take|let)|after fixing|before (choosing|fixing)|order of (choice|limits)|depending on', re.I),
}
SUPPORT = {
    'limit': re.compile(r'\blim|limit|→ ?∞|tends? to|sufficiently large|for (all|every) large', re.I),
    'order': re.compile(r'depend\w* (only )?on|sufficiently (large|small)|there (is|exists)|for (all|every|each)', re.I),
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


def lp_scale_order(b=1, k=1):
    """LP L1520-1576 and Lemma price:modular: with everything else fixed and m -> infinity,
    check in log-log space that U << R << D << m (each beats every power of the one before)
    and that beta*log D_Y <= D^(-a/2) * U^101 tends to zero. Returns the first log log m
    (natural) from which all four inequalities hold with margin 2 in the exponent."""
    import math
    a = 1 / (100 * b * k); delta = a / 100; eps = (delta / 4) ** b / 200
    c = eps * a / 4
    def ok(L):  # L = log log m; compare logs of the log-sizes (no overflow)
        lU = math.log(10 * k * L)                 # log log U, U = X^{10k}, X = log m
        lR = math.log(L * L * math.log(2))        # R = 2^{(log X)^2}
        lD = c * L + math.log(eps * L)            # D = y^{y^{a/4}}, y = X^eps
        lm = L
        lDY = math.log(101) + lU                  # log D_Y = O(U^101)
        t = math.log(2)
        return (lR > lU + t and lD > lR + t and lm > lD + t
                and math.log(a / 2) + lD > lDY + t)
    lo, hi = 1.0, 1e14
    assert ok(hi) and not ok(lo)
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (lo, mid) if ok(mid) else (mid, hi)
    assert all(ok(hi * t) for t in (1.5, 10, 1e3))
    return hi


if __name__ == '__main__':
    L0 = lp_scale_order()
    print('LP scale order (b=k=1): all orderings and beta*log D_Y -> 0 hold from log log m ~ %.3g' % L0)

"""List every citation of OpenAI preprints with locators, per paper. Usage: python3 -I imports.py main.tex KEY..."""
import re, sys, collections
tex = open(sys.argv[1], encoding='utf-8').read()
keys = set(sys.argv[2:])
pat = re.compile(r'\\cite(?:\[([^\]]*)\])?\{([^}]*)\}')
cnt = collections.Counter(); loc = collections.defaultdict(collections.Counter)
for m in pat.finditer(tex):
    for k in m.group(2).split(','):
        k = k.strip()
        if k in keys:
            cnt[k] += 1
            loc[k][(m.group(1) or '').strip()] += 1
for k in sorted(cnt):
    print(f'== {k}: {cnt[k]} citations, {len(loc[k])} distinct locators')
    for l, c in loc[k].most_common(60):
        print(f'   {c:4d}  {l}')

"""Round 158: symbol audit across the release. Finds every symbol given an explicit
definition ("let/set/write/put/fix/define $X = ...", "$X := ...", "$X$ denotes") more than
once in a paper, and flags those with two or more definitions outside proofs, with the
environment and section of each. Usage: python3 -I symbol_audit.py <main.tex> ...
Reads the papers as text only. Limitation: symbols introduced without one of these
phrases are not found, so this is a net for explicit redefinitions, not a full audit.
"""
import re, sys, collections
def scan(path):
    L = open(path, encoding='utf-8', errors='replace').read().split('\n')
    # environment at each line: inside proof?
    inproof = []; depth = 0
    env = []; cur = []
    for l in L:
        for m in re.finditer(r'\\(begin|end)\{(\w+\*?)\}', l):
            if m.group(1) == 'begin': cur.append(m.group(2))
            elif cur and cur[-1] == m.group(2): cur.pop()
        env.append(list(cur))
    sec = []; s = ''
    for l in L:
        m = re.match(r'\\(sub)*section\*?\{(.*?)\}', l)
        if m: s = m.group(2)[:40]
        sec.append(s)
    pat = [re.compile(r'(?:[Ll]et|[Ss]et|[Ww]rite|[Pp]ut|[Ff]ix|[Dd]efine)\s+\$([^$]{1,25}?)\s*(?::=|=|\\coloneqq|\\defeq)'),
           re.compile(r'\$([^$]{1,25}?)\s*(?::=|\\coloneqq|\\defeq)'),
           re.compile(r'\$([^$]{1,25}?)\$\s+(?:denotes?|is defined|stands for)')]
    d = collections.defaultdict(set)
    for i, l in enumerate(L):
        for p in pat:
            for m in p.finditer(l): d[m.group(1).strip()].add(i)
    out = []
    for sym, ls in d.items():
        if len(ls) < 2: continue
        outside = [i for i in sorted(ls) if 'proof' not in env[i]]
        out.append((sym, sorted(ls), outside, [ (i+1, '/'.join(env[i][-2:]) or 'text', sec[i]) for i in sorted(ls)]))
    return out
tot = 0; flag = []
for path in sys.argv[1:]:
    for sym, ls, outside, info in scan(path):
        tot += 1
        if len(outside) >= 2: flag.append((path.split('/')[-3][:28], sym, info))
print('duplicate symbols', tot, 'with two or more definitions outside proofs', len(flag))
for f in flag: print(f)

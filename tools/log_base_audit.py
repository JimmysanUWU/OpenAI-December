"""Round 160: log bases and height normalizations at paper boundaries.
For each paper (path to build/main.tex given on the command line) it prints the sentences
that fix a log base or a height normalization, and every citation of the two papers that
use base-two logarithms (Arithmetic tensor geometry, Euclidean geometry in the asymptotic
spectrum), with whether a base conversion is mentioned within six lines.
Reads the papers as text only. Usage: python3 -I log_base_audit.py <main.tex> ...
"""
import re, sys
CONV = re.compile(r'log(arithm)?s?\s*\\?(log)?\s*2|base[- ]two|binary|bits|natural log|base \$?e', re.I)
BASE = re.compile(r'(logarithms? (are|is) natural|natural logarithms|use binary logarithms|use base|base \$e\$|base-two log|absolute logarithmic (Weil )?height|absolute heights)', re.I)
for path in sys.argv[1:]:
    L = open(path, encoding='utf-8', errors='replace').read().split('\n')
    text = '\n'.join(L)
    keys = set()
    for m in re.finditer(r'\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}', text):
        nxt = text.find('\\bibitem', m.end())
        chunk = text[m.end():nxt if nxt > 0 else m.end() + 600]
        if re.search(r'Arithmetic tensor geometry|Euclidean geometry in the asymptotic', chunk, re.I): keys.add(m.group(1))
    name = path.split('/')[-3][:45]
    print('####', name, 'binary-log keys:', sorted(keys))
    for i, l in enumerate(L):
        if BASE.search(l): print('  convention L%d: %s' % (i + 1, l.strip()[:150]))
    for i, l in enumerate(L):
        for m in re.finditer(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', l):
            if keys & set(k.strip() for k in m.group(1).split(',')):
                near = any(CONV.search(L[j]) for j in range(max(0, i - 6), min(len(L), i + 7)))
                print('  cite L%d conv-nearby=%s: %s' % (i + 1, near, l.strip()[:120]))

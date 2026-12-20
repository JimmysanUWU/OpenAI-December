"""List [\hyperlink{ref:KEY}{KEY}, LOC] citations in a tex file for given keys, with locator counts. python3 -I hlcites.py main.tex KEY..."""
import re, sys, collections
tex = open(sys.argv[1], errors='ignore').read()
for k in sys.argv[2:]:
    locs = collections.Counter(re.findall(r'\[\\hyperlink\{ref:'+re.escape(k)+r'\}\{[^}]*\},\s*([^\]]*)\]', tex))
    print(f'== {k}: {sum(locs.values())}')
    for l, c in locs.most_common(): print(f'  {c:3d} {l}')

import os, re, subprocess, sys
repo, roots = sys.argv[1], sys.argv[2:]
imp = re.compile(r'^\s*(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?([A-Za-z0-9_.«»\']+)', re.M)
seen, frontier, ext = set(), list(roots), set()
sc = os.path.join(repo, '.git/info/sparse-checkout')
while frontier:
    need = [m for m in frontier if m not in seen]
    seen.update(need)
    paths = ['/lean/' + m.replace('.', '/') + '.lean' for m in need]
    missing = [p for p in paths if not os.path.exists(repo + p)]
    if missing:
        with open(sc, 'a') as f: f.write('\n'.join(missing) + '\n')
        subprocess.run(['git', '-c', 'gc.auto=0', '-C', repo, 'read-tree', '-mu', 'HEAD'], check=True, capture_output=True)
    nxt = []
    for m, p in zip(need, paths):
        try: src = open(repo + p, encoding='utf-8').read()
        except FileNotFoundError: print('MISSING', m, file=sys.stderr); continue
        # strip block comments crudely
        src = re.sub(r'/-.*?-/', '', src, flags=re.S)
        for i in imp.findall(src):
            if i.startswith('OAI.') or i.startswith('ComparatorChallenges.'): nxt.append(i)
            else: ext.add(i.split('.')[0])
    frontier = [m for m in set(nxt) if m not in seen]
    print('round: +%d new, total %d' % (len(frontier), len(seen)), file=sys.stderr)
print('\n'.join(sorted(seen)))
print('EXTERNAL ROOTS:', ' '.join(sorted(ext)), file=sys.stderr)

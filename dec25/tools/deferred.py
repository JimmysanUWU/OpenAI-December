"""Closure and cycles when a statement's proof stands in running text.

usage: deferred.py SRC_DIR graph.json ROOT...
A theorem, lemma, proposition or corollary with no proof environment attached is taken to rest on every citation made in the
running text of its own section after the statement.  This over-counts, so a cycle found here has to be read; no cycle
here is stronger evidence than none in cycles.py.  Also lists the outside results cited on the way.
"""
import re, sys, json, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import depgraph
CLAIM = {'theorem', 'lemma', 'proposition', 'corollary'}
SEC = ('section', 'subsection')
def adjacency(src, g):
    """proof edges between statements, plus running-text edges for claims with no proof environment"""
    N = g['nodes']; pos = {}; proved = set()
    for p in ['S1','S2','S3','S4','Ell','BSD','Hol','Art']:
        d = depgraph.parse(p, os.path.join(src, p+'.tex')); t = d['text']
        for k, v in d['nodes'].items(): pos[k] = v['pos']
        order = sorted((v['pos'], k) for k, v in d['nodes'].items() if v['kind'] not in SEC)
        for m in re.finditer(r'\\begin\{proof\}(?:\s*\[((?:[^\[\]]|\[[^\]]*\]|\{[^}]*\})*)\])?', t):
            r = re.search(r'\\(?:[Cc]|auto)?ref\{([^}]*)\}', m.group(1) or '')
            if r:
                for l in r.group(1).split(','):
                    v = d['lab'].get(l.strip())
                    if v: proved.add(v['anchor'])
            else:
                prev = [k for q, k in order if q < m.start()]
                if prev: proved.add(prev[-1])
    adj = collections.defaultdict(set); prose = collections.defaultdict(set)
    for a, b, k in g['edges']:
        if a not in N or b not in N: continue
        if N[a]['kind'] in SEC: prose[a].add(b)
        elif k == 'proof' and N[b]['kind'] not in SEC: adj[a].add(b)
    sec = lambda x: x.split(':')[0]+':'+x.split(':')[1].lstrip('s').split('.')[0]
    used = {}
    for k, v in N.items():
        if v['kind'] in CLAIM and k not in proved:
            own = k.split(':')[0]+':s'+v['sec']
            used[k] = [s for s in prose if sec(s) == sec(k) and (s == own or pos.get(s, 0) > pos[k])]
            for s in used[k]: adj[k] |= {b for b in prose[s] if b != k and N[b]['kind'] not in SEC}
    return adj, used
def closure(adj, root):
    seen = {root}; st = [root]
    while st:
        for b in adj[st.pop()]:
            if b not in seen: seen.add(b); st.append(b)
    return seen
def sccs(adj, V):
    sys.setrecursionlimit(20000); idx = {}; low = {}; S = []; on = set(); out = []
    def f(v):
        idx[v] = low[v] = len(idx); S.append(v); on.add(v)
        for w in adj[v]:
            if w not in V: continue
            if w not in idx: f(w); low[v] = min(low[v], low[w])
            elif w in on: low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            c = []
            while True:
                w = S.pop(); on.discard(w); c.append(w)
                if w == v: break
            if len(c) > 1: out.append(c)
    for v in sorted(V):
        if v not in idx: f(v)
    return out
if __name__ == '__main__':
    g = json.load(open(sys.argv[2])); N = g['nodes']; adj, used = adjacency(sys.argv[1], g)
    print(f'claims with no proof environment: {len(used)}')
    for r in sys.argv[3:]:
        c = closure(adj, r); cnt = collections.Counter(x.split(':')[0] for x in c)
        print(f'{r}: {len(c)} statements {dict(sorted(cnt.items()))}; deferred proofs among them: {sum(x in used for x in c)}')
        for s in sccs(adj, c): print('   cycle:', len(s), ' '.join(sorted(s)))
        src = set(c) | {s for x in c if x in used for s in used[x]}
        e = collections.Counter(k for a, k, *_ in g['ext'] if a in src and k in ('H','R','FullSha','ERH','KatoZeta'))
        print('   outside results of note:', dict(e))
        for a, k, o, _ in g['ext']:
            if a in src and k in ('R','FullSha','ERH'): print('      ', a, k, o)

"""coverage.py graph.json status.json [--src SRC_DIR] [ROOT ...] : how much of a proof-citation closure has been checked.
status.json maps a status word to a list of statements or ranges ("S2:4.2-4.11").
With --src, proofs standing in running text are followed too (deferred.py)."""
import json,sys,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from closure import closure
SRC=None
if '--src' in sys.argv: i=sys.argv.index('--src'); SRC=sys.argv[i+1]; del sys.argv[i:i+2]
g=json.load(open(sys.argv[1])); N=g['nodes']; st=json.load(open(sys.argv[2])); roots=sys.argv[3:] or ['S4:26.3']
isst=lambda x: x in N and N[x]['kind'] not in('section','subsection')
adj=collections.defaultdict(set)
for a,b,k in g['edges']:
    if k=='proof' and isst(a) and isst(b): adj[a].add(b)
if SRC:
    from deferred import adjacency
    adj,_=adjacency(SRC,g)
S={}
for w,l in st.items():
    for r in l:
        p,q=r.split(':')
        if '-' in q:
            a,b=q.split('-'); s=a.split('.')[0]
            for i in range(int(a.split('.')[1]),int(b.split('.')[1])+1): S.setdefault(f'{p}:{s}.{i}',w)
        else: S.setdefault(r,w)
bad=[x for x in S if x not in N]
if bad: print('not in graph:',bad)
for r in roots:
    d,_=closure(adj,[r]); c=collections.Counter(S.get(x,'not read') for x in d)
    print(r,len(d),'statements:',dict(c))
    indeg=collections.Counter(b for a in d for b in adj[a] if b in d)
    print('   most used, not read:',', '.join(f'{x} ({n})' for x,n in indeg.most_common() if S.get(x,'not read') in('not read','statement only'))[:900])

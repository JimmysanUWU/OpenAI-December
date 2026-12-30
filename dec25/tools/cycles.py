"""cycles.py graph.json ROOT... : cycles among numbered statements using citations made inside proofs only."""
import json,sys,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from closure import scc,closure
g=json.load(open(sys.argv[1])); N=g['nodes']; roots=sys.argv[2:]
isst=lambda x: x in N and N[x]['kind'] not in('section','subsection')
adj=collections.defaultdict(set)
for a,b,k in g['edges']:
    if k=='proof' and isst(a) and isst(b): adj[a].add(b)
d,par=closure(adj,roots) if roots else ({x:0 for x in N},{})
print('proof-only closure of',roots,len(d),collections.Counter(x.split(':')[0] for x in d))
for s in sorted(scc(adj,set(d)),key=len,reverse=True):
    print('SCC',len(s))
    ss=set(s)
    for a in sorted(s): print('   ',a,N[a]['kind'],'|',N[a]['title'][:50],'->',sorted(x for x in adj[a] if x in ss))

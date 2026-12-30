"""closure.py graph.json ROOT... : transitive dependencies, cycles, in-degree within the closure."""
import json,sys,collections
def load(f):
    g=json.load(open(f)); adj=collections.defaultdict(set)
    for a,b,k in g['edges']: adj[a].add(b)
    # a cited subsection/section stands for itself only (prose); expand 'sX' -> prose of its subsections
    return g,adj
def closure(adj,roots,skip=()):
    depth={r:0 for r in roots}; q=collections.deque(roots); par={}
    while q:
        a=q.popleft()
        for b in sorted(adj.get(a,())):
            if b in depth or b in skip: continue
            depth[b]=depth[a]+1; par[b]=a; q.append(b)
    return depth,par
def scc(adj,nodes):
    sys.setrecursionlimit(100000); idx={};low={};st=[];on=set();out=[];c=[0]
    def f(v):
        idx[v]=low[v]=c[0];c[0]+=1;st.append(v);on.add(v)
        for w in adj.get(v,()):
            if w not in nodes: continue
            if w not in idx: f(w); low[v]=min(low[v],low[w])
            elif w in on: low[v]=min(low[v],idx[w])
        if low[v]==idx[v]:
            s=[]
            while True:
                w=st.pop();on.discard(w);s.append(w)
                if w==v: break
            if len(s)>1: out.append(s)
    for v in nodes:
        if v not in idx: f(v)
    return out
if __name__=='__main__':
    g,adj=load(sys.argv[1]); N=g['nodes']; roots=sys.argv[2:]
    d,par=closure(adj,roots)
    st=[x for x in d if x in N and N[x]['kind'] not in('section','subsection')]
    print('closure:',len(d),'nodes, statements by paper:',collections.Counter(x.split(':')[0] for x in st))
    ind=collections.Counter()
    for a in d:
        for b in adj.get(a,()):
            if b in d: ind[b]+=1
    print('most cited inside the closure:')
    for b,c in ind.most_common(60):
        if b in N: print(f'  {c:4d} depth {d[b]:2d} {b:9s} {N[b]["kind"]:11s} {N[b]["title"][:70]}')
    S=scc(adj,set(d)); print('strongly connected components:',len(S),[len(s) for s in S])

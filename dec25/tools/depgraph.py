"""Dependency graph of the family-387 papers, read from their LaTeX source.

usage: depgraph.py SRC_DIR OUT.json      (SRC_DIR holds S1.tex S2.tex S3.tex S4.tex Ell.tex BSD.tex [Hol.tex Art.tex])

Nodes: numbered statements ("S3:83.8") and prose of subsections ("S3:s83.1").
Edges: proof(A) or statement(A) or definition text cites B.  Kinds: "stmt", "proof".
"""
import re, sys, json, os
KEY = {'II':'S1','III':'S2','IV':'S3','V':'Ell','VI':'S4','VII':'BSD','VIII':'Art','I':'Hol','ArtinI':'Hol'}
THM = {'theorem','lemma','proposition','corollary','claim','definition','convention','construction',
       'notation','assumption','example','remark'}
ALIAS = {'thm':'theorem','prop':'proposition','cor':'corollary','rem':'remark'}   # names used in Hol.tex
EQ = {'equation','align','gather','multline','alignat','flalign','eqnarray'}
def strip(t):
    return '\n'.join(re.sub(r'(?<!\\)%.*','',l) for l in t.split('\n'))
TOK = re.compile(r'\\(begin|end)\{([A-Za-z]+\*?)\}|\\(section|subsection|subsubsection|part)(?![A-Za-z])(\*?)|\\label\{([^}]*)\}|\\(Cref|cref|ref|eqref|autoref|hyperref)(?:\{([^}]*)\}|\[([^\]]*)\])|\\cite(?:\[((?:[^\[\]]|\[[^\]]*\])*)\])?\{([^}]*)\}|\\appendix|\\\\|\\(nonumber|notag|tag)|\\bibitem|\\((?:ref)?stepcounter|addtocounter|setcounter)\{(section|theorem|equation)\}(?:\{(-?\d+)\})?')
def parse(paper, path):
    raw = open(path, encoding='utf8').read()
    i = raw.index(r'\begin{document}'); t = strip(raw[i:])
    # line numbers relative to file: strip keeps newlines
    base = raw[:i].count('\n')+1
    sec=sub=thm=eq=0; appendix=False
    nodes={}; lab={}; edges=[]; stack=[]; last=None; pend_eq=None
    cur_sec='0'
    def secname(): return chr(64+sec) if appendix else str(sec)
    def owner():
        for kind,nid in reversed(stack):
            if kind in('thm','proof') : return (nid, 'stmt' if kind=='thm' else 'proof')
        return (f'{paper}:s{cur_sec}', 'proof')
    last_anchor=None
    for m in TOK.finditer(t):
        line = base + t.count('\n',0,m.start()) if False else None
        g=m.groups()
        if m.group(0)==r'\bibitem': break
        if g[11]:                       # explicit counter changes (used by BSD.tex and the introductions)
            c,n=g[12],g[13]
            if n is None and g[11] in ('stepcounter','refstepcounter'): n,mode='1','add'
            elif n is None: continue
            else: mode='add' if g[11]=='addtocounter' else 'set'
            v=lambda x: x+int(n) if mode=='add' else int(n)
            if c=='section':
                sec=v(sec)
                if 'stepcounter' in g[11]: thm=eq=sub=0; cur_sec=secname()
            elif c=='theorem': thm=v(thm)
            else: eq=v(eq)
            continue
        if g[0]=='begin':
            env=ALIAS.get(g[1],g[1]); e=env.rstrip('*')
            if e in THM and not env.endswith('*'):
                thm+=1; nid=f'{paper}:{secname()}.{thm}'
                title=re.match(r'\s*\[((?:[^\[\]]|\[[^\]]*\])*)\]', t[m.end():m.end()+400])
                nodes[nid]=dict(kind=e,title=(title.group(1) if title else ''),pos=m.start(),sec=cur_sec)
                stack.append(('thm',nid)); last=nid; last_anchor=nid
            elif e=='proof':
                mm=re.match(r'\s*\[((?:[^\[\]]|\[[^\]]*\]|\{[^}]*\})*)\]', t[m.end():m.end()+400])
                target=('?',last)
                if mm:
                    r=re.search(r'\\(?:[Cc]|auto)?ref\{([^}]*)\}', mm.group(1))
                    if r: target=('lab',r.group(1).split(',')[0])
                stack.append(('proof',target))
            elif env in EQ:
                eq+=1; stack.append(('eq',f'{secname()}.{eq}')); 
            elif e in EQ: stack.append(('eqs',None))
            else: stack.append(('o',env))
        elif g[0]=='end':
            env=g[1]
            if stack: stack.pop()
        elif g[2]:
            if g[3]=='*': continue
            if g[2]=='section': sec+=1; sub=0; thm=0; eq=0; cur_sec=secname()
            elif g[2]=='subsection': sub+=1; cur_sec=f'{secname()}.{sub}'
            else: continue
            nid=f'{paper}:s{cur_sec}'
            ti=re.match(r'\s*(?:\[[^\]]*\])?\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}', t[m.end():m.end()+400])
            nodes[nid]=dict(kind=g[2],title=ti.group(1) if ti else '',pos=m.start(),sec=cur_sec); last_anchor=nid
        elif g[4] is not None:
            top=stack[-1] if stack else None
            ineq=next((s for s in reversed(stack) if s[0]=='eq'),None)
            o,_=owner()
            lab[g[4]]= dict(owner=o, anchor=last_anchor, eq=ineq[1] if ineq else None)
        elif m.group(0)==r'\\':
            if stack and stack[-1][0]=='eq':
                pass
        elif g[5]:
            labs=(g[6] or g[7] or '')
            for l in labs.split(','):
                edges.append((owner(), ('lab',l.strip()), m.start()))
        elif g[9] is not None:
            opt=g[8] or ''; opt=re.sub(r'\\in[A-Z][A-Za-z]*\{[a-z]*\}\{([^}]*)\}', r'\1', opt)
            for k in g[9].split(','):
                k=k.strip()
                if k in KEY and KEY[k]!=paper: edges.append((owner(), ('cite',KEY[k],opt), m.start()))
                else: edges.append((owner(), ('ext',k,opt), m.start()))
        elif m.group(0)==r'\appendix': appendix=True; sec=0
    return dict(nodes=nodes,lab=lab,edges=edges,text=t)
def main(src,out):
    P={}
    for p in ['S1','S2','S3','S4','Ell','BSD','Hol','Art']:
        f=os.path.join(src,p+'.tex')
        if os.path.exists(f): P[p]=parse(p,f)
    eqmap={p:{} for p in P}
    for p,d in P.items():
        for l,v in d['lab'].items():
            if v['eq']:
                o=v['owner']
                eqmap[p][v['eq']]=o
    def res(p,o):
        # owner of proof target
        nid=o
        if isinstance(nid,tuple):
            if nid[0]=='?': return nid[1]
            v=P[p]['lab'].get(nid[1]); 
            return (v and (v['anchor'] if not isinstance(v['owner'],str) or True else v['owner'])) 
        return nid
    E=set(); EXT=set(); bad=[]
    for p,d in P.items():
        for (o,kind),tgt,pos in d['edges']:
            a=res(p,o)
            if a is None: bad.append((p,o,tgt)); continue
            if tgt[0]=='lab':
                v=d['lab'].get(tgt[1])
                if not v: bad.append((p,'nolabel',tgt[1])); continue
                b=res(p,v['owner']) if v['eq'] else v['anchor']
                if b and b!=a: E.add((a,b,kind))
            elif tgt[0]=='cite':
                q,opt=tgt[1],tgt[2]
                if q not in P: E.add((a,q+':'+opt,kind)); continue
                hit=False
                for x in re.finditer(r'\((\d+|[A-Z])\.(\d+)\)', opt):
                    b=eqmap[q].get(f'{x[1]}.{x[2]}'); hit=True
                    b=res(q,b) if b else f'{q}:eq{x[1]}.{x[2]}'
                    E.add((a,b,kind))
                opt2=re.sub(r'\((\d+|[A-Z])\.(\d+)\)','',opt)
                sect=False
                for x in re.finditer(r'(Section|Sections|Subsection|\\S|Part|Parts|Theorem|Theorems|Lemma|Lemmas|Proposition|Propositions|Corollary|Corollaries|Definition|Definitions|Example|Examples|Remark|Remarks|Construction|Convention|Notation|Claim)|(?<![\d.])(\d+|[A-Z])\.(\d+)|(?<![\d.])(\d+)(?![\d.])', opt2):
                    if x[1]: sect = x[1] in ('Section','Sections','Subsection','\\S'); part=x[1].startswith('Part'); continue
                    if x[2]:
                        b=f'{q}:s{x[2]}.{x[3]}' if sect else f'{q}:{x[2]}.{x[3]}'
                        if b not in P[q]['nodes']: bad.append((a,'missing',b,opt)); 
                        E.add((a,b,kind)); hit=True
                    elif x[4] and sect and not part:
                        E.add((a,f'{q}:s{x[4]}',kind)); hit=True
                if not hit: E.add((a,q+':paper',kind))
            else: EXT.add((a,tgt[1],tgt[2],kind))
    N={k:{kk:vv for kk,vv in v.items() if kk!='pos'} for p in P for k,v in P[p]['nodes'].items()}
    json.dump(dict(nodes=N,edges=sorted(E),ext=sorted(EXT),bad=bad),open(out,'w'),indent=0)
    from collections import Counter
    print({p:Counter(v['kind'] for v in P[p]['nodes'].values()).total() for p in P}, len(E),'edges',len(EXT),'external', len(bad),'unresolved')
    for b in bad[:40]: print('  ?',b)
if __name__=='__main__': main(*sys.argv[1:3])

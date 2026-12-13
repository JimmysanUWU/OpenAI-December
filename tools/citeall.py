import re,os,glob
root='/home/user/untrusted/oai/preprints/'
txt='/home/user/work/pdftxt/'
N=r'([A-Z]\.\d+|\d+\.\d+)'
tot=0;bad=[]
for d in sorted(os.listdir(root)):
    f=root+d+'/build/main.tex'
    if not os.path.exists(f): continue
    tex=open(f,errors='ignore').read()
    keys={}
    for m in re.finditer(r'\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}(.{0,600})',tex,re.S):
        mm=re.search(r'preprints/([^/}]+)/paper\.pdf',m.group(2))
        if mm and os.path.exists(txt+mm.group(1)+'.txt'): keys[m.group(1)]=mm.group(1)
    for key,tgt in keys.items():
        t=open(txt+tgt+'.txt',errors='ignore').read()
        for loc in re.findall(r'\\cite[pt]?\[([^\]]*)\]\{'+re.escape(key)+r'\}',tex):
            loc=loc.replace('Lemmas','Lemma').replace('Theorems','Theorem').replace('Propositions','Proposition').replace('Corollaries','Corollary')
            last=None
            for kind,num in re.findall(r'(Theorem|Lemma|Proposition|Corollary|Section|Definition|Remark|Example|equation|eq\.)?~?\s?'+N,loc):
                if kind: last=kind
                if last in ('Theorem','Lemma','Proposition','Corollary'):
                    tot+=1
                    if not re.search(re.escape(last)+r' '+re.escape(num)+r'\s*(\([^)]{0,90}\)|\.)',t):
                        # try any kind with that number as header
                        alt=re.search(r'(Theorem|Lemma|Proposition|Corollary|Definition|Remark|Example) '+re.escape(num)+r'\s*(\([^)]{0,90}\)|\.)',t)
                        bad.append((d[:40],key,last,num,alt.group(0)[:80] if alt else None))
print('checked',tot)
for b in sorted(set(bad)): print(b)

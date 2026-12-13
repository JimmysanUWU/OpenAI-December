import sys,re,os
root=sys.argv[1]; start=sys.argv[2]
seen=set(); stack=[start]; mathlib=set()
def path(m): return os.path.join(root,*m.split('.'))+'.lean'
def strip(src):
    src=re.sub(r'/-.*?-/','',src,flags=re.S)
    return re.sub(r'--[^\n]*','',src)
bad=[]
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m)
    p=path(m)
    if not os.path.exists(p):
        mathlib.add(m.split('.')[0]); continue
    s=open(p).read(); c=strip(s)
    for mm in re.findall(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.]+)',s,flags=re.M): stack.append(mm)
    for kw in ['sorry','axiom','native_decide','implemented_by','extern','unsafe','ofReduceBool','admit','decide := true','debug.skipKernelTC','modifyEnv','addDecl','run_cmd','run_elab','run_meta','elab','macro']:
        if re.search(r'(?<![\w.])'+re.escape(kw)+r'(?![\w])',c): bad.append((m,kw))
own=[m for m in seen if os.path.exists(path(m))]
print('files in closure:',len(own),'external roots:',sorted(mathlib))
print('hits:',bad[:20])

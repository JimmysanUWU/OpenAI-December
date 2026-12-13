import sys,re,os,collections
root=sys.argv[1]; starts=sys.argv[2:]
def path(m): return os.path.join(root,*m.split('.'))+'.lean'
def strip(src):
    src=re.sub(r'/-.*?-/','',src,flags=re.S); return re.sub(r'--[^\n]*','',src)
seen=set(); stack=list(starts); ext=set()
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m); p=path(m)
    if not os.path.exists(p): ext.add(m.split('.')[0]); continue
    s=open(p).read()
    stack+=re.findall(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.]+)',s,flags=re.M)
own=sorted(m for m in seen if os.path.exists(path(m)))
print('union files',len(own),'external',sorted(ext))
danger=['sorry','admit','axiom','native_decide','implemented_by','extern','unsafe','ofReduceBool','ofNat_reduceBool','debug.skipKernelTC','modifyEnv','addDecl','addAndCompile','setEnv','run_cmd','run_elab','run_meta','opaque','partial']
hits=collections.defaultdict(list); meta=collections.Counter()
for m in own:
    c=strip(open(path(m)).read())
    for kw in danger:
        if re.search(r'(?<![\w.])'+re.escape(kw)+r'(?![\w])',c): hits[kw].append(m)
    for kw in ['elab','macro','syntax','macro_rules','elab_rules']:
        if re.search(r'(?<![\w.])'+kw+r'(?![\w])',c): meta[kw]+=1
for k,v in hits.items(): print(k,len(v),v[:12])
print('meta files',dict(meta))

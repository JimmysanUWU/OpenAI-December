import re, sys, collections
repo, lst = sys.argv[1], sys.argv[2]
pats = {
 'sorry': r'\bsorry\b', 'admit': r'\badmit\b', 'axiom_decl': r'^\s*(?:private\s+|protected\s+)?axiom\s',
 'native_decide': r'native_decide|ofReduceBool|Lean\.ofReduceNat|decide\s*\+\s*native|\bnative\b',
 'implemented_by/extern': r'implemented_by|@\[extern', 'unsafe': r'\bunsafe\b',
 'skipKernelTC': r'skipKernelTC|debug\.skip', 'opaque': r'^\s*(?:private\s+)?opaque\s',
 'elab/macro/syntax': r'^\s*(?:@\[[^\]]*\]\s*)?(?:elab|macro|syntax|macro_rules|elab_rules)\b',
 'run_cmd/initialize': r'\brun_cmd\b|^\s*initialize\b|\brun_elab\b|\brun_meta\b',
 'addDecl': r'addDecl|addAndCompile|Environment\.add|modifyEnv|setEnv',
}
hits = collections.defaultdict(list)
for m in open(lst).read().split():
    p = repo + '/lean/' + m.replace('.', '/') + '.lean'
    src = open(p, encoding='utf-8').read()
    nocom = re.sub(r'/-.*?-/', '', src, flags=re.S)
    nocom = re.sub(r'--[^\n]*', '', nocom)
    for k, pat in pats.items():
        for mm in re.finditer(pat, nocom, flags=re.M):
            ln = nocom[:mm.start()].count('\n') + 1
            line = nocom.splitlines()[ln-1].strip()[:140]
            hits[k].append(f'{m}:{ln}: {line}')
for k in pats:
    print(f'== {k}: {len(hits[k])}')
    for h in hits[k][:12]: print('   ', h)

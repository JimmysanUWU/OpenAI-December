"""Static audit of a Lean solution module's transitive import closure inside the OAI tree (no build).
Reports file/line counts, external packages reached, and suspicious tokens (sorry, axiom, opaque, extern,
implemented_by, native_decide, unsafe, debug.skipKernelTC, ofReduceBool, Lean.trustCompiler, macro/elab/
syntax redefinitions, csimp). Usage: python3 -I lean_closure_audit.py LEAN_ROOT Module.Name [...]"""
import re, os, sys, collections
root = sys.argv[1].rstrip('/')
SUS = {'sorry': r'\bsorry\b', 'axiom': r'^\s*(private\s+|protected\s+)?axiom\b', 'opaque': r'^\s*(private\s+|protected\s+)?opaque\b',
       'extern': r'@\[\s*extern', 'implemented_by': r'implemented_by', 'native_decide': r'native_decide|Lean\.ofReduceBool|ofReduceBool',
       'unsafe': r'\bunsafe\b', 'skipKernel': r'skipKernelTC|debug\.skip', 'trustCompiler': r'trustCompiler',
       'elab/macro': r'^\s*(elab|macro|syntax|macro_rules|elab_rules)\b', 'csimp': r'@\[\s*csimp'}
def path(mod): return os.path.join(root, *mod.split('.')) + '.lean'
def strip_comments(s):
    s = re.sub(r'/-.*?-/', lambda m: '\n'*m.group(0).count('\n'), s, flags=re.S)
    return re.sub(r'--[^\n]*', '', s)
for top in sys.argv[2:]:
    seen, stack, ext = set(), [top], collections.Counter()
    while stack:
        m = stack.pop()
        if m in seen: continue
        seen.add(m)
        p = path(m)
        if not os.path.exists(p): ext[m.split('.')[0]] += 1; continue
        src = open(p, errors='ignore').read()
        for im in re.findall(r'^\s*(?:public\s+|meta\s+)*import\s+(?:all\s+)?([\w.«»\-]+)', src, re.M):
            stack.append(im)
    local = [m for m in seen if os.path.exists(path(m))]
    lines = 0; hits = collections.defaultdict(list)
    for m in local:
        s = strip_comments(open(path(m), errors='ignore').read()); lines += s.count('\n')
        for k, pat in SUS.items():
            for i, ln in enumerate(s.split('\n')):
                if re.search(pat, ln, re.M): hits[k].append(f'{m}:{i+1}: {ln.strip()[:100]}')
    print(f'== {top}: {len(local)} local files, {lines} lines (comments stripped); external roots: {dict(ext)}')
    for k in SUS:
        print(f'   {k:15s} {len(hits[k])}')
        for h in hits[k][:8]: print('        ', h)

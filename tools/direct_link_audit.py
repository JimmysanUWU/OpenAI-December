"""Round 164 (C), second part: the 38 direct PDF links (\\href ... #nameddest=...) from one paper to a
named result in another, outside the Monodromy macro (AC 23, Schanuel 9, LP 3, MT 2, ZV 1).
For each link it finds the page of the named destination in the target PDF (page tree and name
tree parsed from the bytes; nothing executed) and checks that the displayed text, or the number
in the anchor, appears on that page of the target's PDF text. Opaque anchors such as Monodromy's
theorem.102 are checked by the name and number shown in the link.
Usage: python3 -I direct_link_audit.py <preprints root> <pdf text dir>
"""
import re, sys, zlib, glob
root, txt = sys.argv[1], sys.argv[2]
def dest_pages(path):
    data = open(path, 'rb').read()
    objs = {}
    for m in re.finditer(rb'(\d+) 0 obj(.*?)endobj', data, re.S):
        objs[int(m.group(1))] = m.group(2)
    # object streams
    for n, body in list(objs.items()):
        if b'/Type/ObjStm' in body.replace(b' ', b'') :
            hm = re.search(rb'/N (\d+)', body); fm = re.search(rb'/First (\d+)', body)
            sm = re.search(rb'stream\r?\n', body)
            try: raw = zlib.decompressobj().decompress(body[sm.end():])
            except Exception: continue
            N, F = int(hm.group(1)), int(fm.group(1))
            hdr = list(map(int, raw[:F].split()))
            for i in range(N):
                on, off = hdr[2*i], hdr[2*i+1]
                end = hdr[2*i+3] if i + 1 < N else len(raw) - F
                objs[on] = raw[F+off:F+end]
    def kids(n):
        b = objs[n]
        if re.search(rb'/Type\s*/Page\b(?!s)', b): return [n]
        km = re.search(rb'/Kids\s*\[([^\]]*)\]', b)
        out = []
        for k in re.findall(rb'(\d+) 0 R', km.group(1)): out += kids(int(k))
        return out
    root = None
    for n, b in objs.items():
        if re.search(rb'/Type\s*/Pages', b) and not re.search(rb'/Parent', b): root = n
    pages = {p: i + 1 for i, p in enumerate(kids(root))}
    res = {}
    for n, b in objs.items():
        for m in re.finditer(rb'\(([^()]{1,60})\)\s*(?:(\d+) 0 R|\[\s*(\d+) 0 R)', b):
            name = m.group(1).decode('latin1')
            if m.group(3): res[name] = pages.get(int(m.group(3)))
            else:
                t = objs.get(int(m.group(2)), b'')
                pm = re.search(rb'/D\s*\[\s*(\d+) 0 R', t) or re.search(rb'^\s*\[\s*(\d+) 0 R', t)
                if pm: res[name] = pages.get(int(pm.group(1)))
    return res

links=[]
for f in glob.glob(root+'/*/build/main.tex'):
    src=f.split('/')[-3][:28]
    for m in re.finditer(r'href\{https://github.com/openai/math/blob/main/preprints/([^/]*)/paper\.pdf\\#nameddest=([^}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}',open(f).read()):
        if m.group(2)=='#1': continue
        links.append((src,m.group(1),m.group(2),m.group(3)))
bytgt={}
for l in links: bytgt.setdefault(l[1],set()).add(l[2])
pages={}
for tgt,names in bytgt.items():
    res=dest_pages(f'{root}/{tgt}/paper.pdf')
    for n in names: pages[(tgt,n)]=res.get(n)
bad=0
for src,tgt,n,disp in links:
    p=pages[(tgt,n)]
    t=open(glob.glob(txt+'/'+tgt[:30]+'*.txt')[0],errors='ignore').read().split('\f')
    d=re.sub(r'\\emph\{([^}]*)\}',r'\1',disp); d=re.sub(r'\\S|~',' ',d).replace("\\'",'').strip()
    d=re.sub(r'^(Lemma|Theorem)\s+','',d)
    key=re.sub(r'\s+',' ',d)
    num=n.split('.',1)[1] if re.match(r'(theorem|lemma|proposition|corollary|section|subsection)\.\d',n) and not tgt.startswith('Monodromy') else None
    pg=re.sub(r'\s+',' ',t[p-1]) if p else ''
    parts=[x.strip(' ()') for x in re.split(r'\(', key)] if '(' in key else [key]
    ok = p is not None and (all(x.lower() in pg.lower() for x in parts) or (num and num in pg))
    if not ok: bad+=1
    print('OK ' if ok else 'BAD', src, '->', tgt[:24], n, '|', key, '| page', p)
print('links',len(links),'bad',bad)

assert bad == 0
print('ALL PASS')

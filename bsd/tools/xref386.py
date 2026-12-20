"""Check every numbered citation (Theorem/Lemma/Proposition/Corollary/Definition) from the family-386 papers
into OpenAI preprints against the cited PDF's text. Usage: python3 -I xref386.py PREPRINTS_DIR TXT_DIR"""
import re, os, sys
root, txt = sys.argv[1].rstrip('/')+'/', sys.argv[2].rstrip('/')+'/'
N = r'([A-Z]\.\d+(?:\.\d+)?|\d+\.\d+(?:\.\d+)?)'
KINDS = ('Theorem','Lemma','Proposition','Corollary','Definition','Remark','Example','Conjecture')
tot = 0; bad = []
for d in sorted(x for x in os.listdir(root) if x.endswith('December-19-2026')):
    tex = open(root+d+'/build/main.tex', errors='ignore').read()
    keys = {}
    for m in re.finditer(r'\\(?:bibitem|refitem)(?:\[[^\]]*\])?\{([^}]*)\}(.{0,700})', tex, re.S):
        mm = re.search(r'preprints/([^/}]+)/[A-Za-z0-9_.-]+\.pdf', m.group(2))
        if mm: keys.setdefault(m.group(1), mm.group(1))
    for key, tgt in keys.items():
        if not os.path.exists(txt+tgt+'.txt'):
            print('no text for', key, tgt); continue
        t = open(txt+tgt+'.txt', errors='ignore').read()
        locs = re.findall(r'\\cite[a-z]*\[([^\]]*)\]\{'+re.escape(key)+r'\}', tex)
        locs += re.findall(r'\[\\hyperlink\{ref:'+re.escape(key)+r'\}\{[^}]*\},\s*([^\]]*)\]', tex)
        for loc in locs:
            last = None
            for word, num in re.findall(r'([A-Za-z]+)?[~\s]*\(?'+N, loc.replace('\\S','Section ')):
                w = word.rstrip('s') if word else ''
                if w in KINDS or w in ('Section','Sections','equation','eq','Chapter','Appendix'): last = w
                elif word: last = None
                if last in KINDS:
                    tot += 1
                    if not re.search(re.escape(last)+r' '+re.escape(num)+r'\s*(\([^)]{0,120}\)|\.)', t):
                        alt = re.search(r'('+'|'.join(KINDS)+r') '+re.escape(num)+r'\s*(\([^)]{0,90}\)|\.)', t)
                        bad.append((d[:30], key, last, num, alt.group(0)[:80] if alt else None))
print('checked', tot)
for b in sorted(set(bad)): print(b)

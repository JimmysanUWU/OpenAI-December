"""Classify each citation of a sibling OpenAI paper in the RH paper as 'compare/see' (expository) or
'use' (load-bearing), from the words in the same sentence before the bracket. Prints counts per key and
the 'use' sentences for the keys given on the command line. Usage: rh_import_use_audit.py RH.txt KEY..."""
import re, sys, collections
txt=open(sys.argv[1]).read().replace('\n',' ')
keys=sys.argv[2:] or ['SA','ERH','AH','AR','ET','HC','AAC','Sernau']
cmp_words=re.compile(r'\b(compare|Compare|see|See|cf\.|Cf\.|as in|similar|analogous|also)\b')
out=collections.defaultdict(lambda:[0,0]); uses=collections.defaultdict(list)
for k in keys:
    for m in re.finditer(r'\['+re.escape(k)+r'[,\]]',txt):
        i=m.start()
        start=max(txt.rfind('. ',0,i),txt.rfind('. ',0,i-1))+2
        start=max(start,i-300)
        pre=txt[start:i]
        if cmp_words.search(pre) or re.search(r'(and|or) \[[A-Za-z]+, [^\]]*\]\s*$',pre) and cmp_words.search(txt[max(0,i-400):i]):
            out[k][0]+=1
        else:
            out[k][1]+=1; uses[k].append(txt[max(0,i-160):i+90])
for k in keys: print(f"{k}: compare/see {out[k][0]}, use {out[k][1]}")
for k in keys:
    for u in uses[k]: print(f"--- {k}: ...{u}...")

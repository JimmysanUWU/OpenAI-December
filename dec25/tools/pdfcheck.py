"""Check the parser's statement numbers against the numbers printed in the PDFs.
usage: pdfcheck.py graph.json PAPER=pdftotext_output.txt ...
A node matches if "Kind N.M" occurs at the start of a line of the PDF text, followed by its title if it has one."""
import json,re,sys
G=json.load(open(sys.argv[1])); N=G['nodes']
for a in sys.argv[2:]:
    p,f=a.split('=',1); t=open(f,encoding='utf8',errors='replace').read()
    printed=set(re.findall(r'(?m)^\s*(Theorem|Lemma|Proposition|Corollary|Claim|Definition|Convention|Construction|Notation|Assumption|Example|Remark)\s+([0-9A-Z]+\.[0-9]+)',t))
    mine={(d['kind'].capitalize(),n.split(':')[1]) for n,d in N.items() if n.startswith(p+':') and ':s' not in n}
    miss=sorted(mine-printed)
    print(p,'parsed',len(mine),'matched',len(mine&printed),'missing',miss[:12])

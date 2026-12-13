import sys,random,os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # derivbound.py sits beside this file
from derivbound import run
rng=random.Random(int(sys.argv[1]))
for spec in sys.argv[2:]:
    p,s,sig,T,n=map(int,spec.split(','))
    f,w=run(p,s,sig,T,n,rng)
    print(f'p={p} s={s} sigma={sig} T={T}: {n} trials, failures {f}, min slack {w}',flush=True)

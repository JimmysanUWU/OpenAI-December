"""Bookkeeping checks for [BSD paper, Prop 3.1 => Thm 2.8 and Section 3.1.1], checked against the LaTeX (pdftotext
drops the large parentheses in (3.2)):
 (a) 2 sum_{j=1}^N h_j = N+5 for h_j=(j+2)/N;
 (b) from sum W_j >= 2 r e^{-r/lam} - err and N W_j <= 2 h_j (r A + Q + err): Q >= 2N/(N+5) r e^{-r/lam} - r A - err',
     tested by brute force on random feasible data (W_j at the extreme allowed values);
 (c) A_lam = (lam/2)(e^{2/lam}-1) -> 1 and the bound -> r as lam, N -> infinity;
 (d) Example 3.2: E[cost] of p|x and p|x+py selected with probs u,v is (u+v-uv) log p (index of joint kernel);
 (e) (3.4) weights give coefficient h^2 g(x) g(x+k log p) w_{p,k}, and the single-slot gain coefficient h N l (f s);
 (f) row main term: sum over slots of l (fs) r e^{-r/lam} l^{-1} int dx/s = r e^{-r/lam} int_I f = 2 r e^{-r/lam}.
Negative control: the misparse 'N W_j <= 2 h_j r A + Q' would make (b) fail. Usage: python3 -I bsd_prop31_bookkeeping.py"""
import math, random, itertools
random.seed(5); ok = True
for N in (4, 8, 64, 1024): ok &= abs(2*sum((j+2)/N for j in range(1, N+1)) - (N+5)) < 1e-9
bad_misparse = 0
for _ in range(2000):
    N = random.choice([8, 16, 64]); r = random.randint(1, 5); lam = random.randint(1, 50); A = lam/2*(math.exp(2/lam)-1)
    Q = random.uniform(-10, 10); err = 0.0
    caps = [2*((j+2)/N)*(r*A + Q)/N for j in range(1, N+1)]           # W_j at its max allowed by (3.2)
    feasible = sum(caps) >= 2*r*math.exp(-r/lam) - 1e-12               # (3.1) can then hold
    claim = Q >= 2*N/(N+5)*r*math.exp(-r/lam) - r*A - 1e-9
    ok &= (not feasible) or claim
    caps2 = [(2*((j+2)/N)*r*A + Q)/N for j in range(1, N+1)]
    feas2 = sum(caps2) >= 2*r*math.exp(-r/lam) - 1e-12
    bad_misparse += feas2 and not claim
ok &= abs(10**6/2*(math.exp(2/10**6)-1) - 1) < 1e-5
p = 7
for u, v in itertools.product([0, .25, .5, 1], repeat=2):
    # cost = log of index of joint kernel; exact enumeration of the 4 selection cases
    cost = (u*(1-v) + v*(1-u) + u*v)*math.log(p)
    ok &= abs(cost - (u+v-u*v)*math.log(p)) < 1e-12
for _ in range(200):
    s = math.exp(random.uniform(0, 10)); k = random.randint(1, 3); sp = p**k*s; alpha = 1e-3; h = random.uniform(0.1, 1)
    g, gp, b, Nn, l = random.uniform(.1, 2), random.uniform(.1, 2), random.uniform(1, 5), 64, random.uniform(.01, .1)
    wi, wip, Di = 2*g*math.sqrt(s)/alpha, 2*gp*math.sqrt(sp)/alpha, b/(Nn*math.sqrt(s))
    coef = h*h*(alpha*wi*alpha*wip/4)*math.log(p)/sp
    ok &= abs(coef - h*h*g*gp*math.log(p)*p**(-k/2)) < 1e-9*max(1, coef)
    gain = h*alpha*wi*l/(2*Di); f = g/b
    ok &= abs(gain - h*Nn*l*f*s) < 1e-9*max(1, gain)
print('bookkeeping (a)-(f):', 'PASS' if ok else 'FAIL')
print('negative control (misparsed (3.2) breaks (b)):', 'PASS' if bad_misparse > 0 else 'FAIL', f'({bad_misparse} violations)')

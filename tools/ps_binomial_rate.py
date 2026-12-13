# Astra's sharpness example for the finite comparison in p-adic Schanuel (14 Dec 2026):
# T = |00> + z|11>, value of the coefficient at exponent j in power l is g log C(l,j), weight w.
# a_l = (1/l) max_j {g log C(l,j) - w j}.  Claim: a_l = g log(1+e^{-w/g}) + (g/l) log max_j Pr{Bin(l,tau)=j},
# tau = 1/(1+e^{w/g}), and a - a_l = g log(l)/(2l) + O(1/l).  Own code, own recurrence.
import math
fails = []
def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok: fails.append(name)
def logC(l, j): return math.lgamma(l+1) - math.lgamma(j+1) - math.lgamma(l-j+1)

# 1. the identity, for several (g, w)
worst = 0.0
for g, w in ((1.0, 1.0), (0.5, 2.0), (2.0, 0.3), (1.0, math.log(2))):
    tau = 1/(1+math.exp(w/g)); a = g*math.log(1+math.exp(-w/g))
    for l in (1, 2, 5, 17, 100, 1000, 10**5):
        al = max(g*logC(l, j) - w*j for j in range(l+1))/l
        pmax = max(logC(l, j) + j*math.log(tau) + (l-j)*math.log(1-tau) for j in range(l+1))
        worst = max(worst, abs(al - (a + g*pmax/l)))
check(f"identity a_l = a + (g/l) log max Pr (max error {worst:.2e})", worst < 1e-9)

# 2. the rate: l(a - a_l)/g - (1/2) log l -> (1/2) log(2 pi tau (1 - tau))
g, w = 1.0, 1.0
tau = 1/(1+math.exp(w/g)); a = g*math.log(1+math.exp(-w/g)); lim = 0.5*math.log(2*math.pi*tau*(1-tau))
errs = []
for l in (10**3, 10**4, 10**5, 10**6):
    j0 = int((l+1)*tau)
    al = max(g*logC(l, j) - w*j for j in range(max(0, j0-3), min(l, j0+3)+1))/l
    errs.append(abs(l*(a-al)/g - 0.5*math.log(l) - lim))
check(f"l(a-a_l)/g - log(l)/2 -> log(2 pi tau(1-tau))/2 (errors {[f'{e:.1e}' for e in errs]})",
      errs[-1] < 1e-5 and errs[-1] < errs[0])

# 3. exact integers at tau = 1/3: row_l[i] = C(l,i) 2^(l-i), Pr = row/3^l.
#    mode at floor((l+1)/3) and 1/4 <= l * Pr_max^2 <= 1 for l <= 1024
row = [1]; ok = True; bad = None
for l in range(1, 1025):
    old = row
    row = [2*(old[i] if i < len(old) else 0) + (old[i-1] if i >= 1 else 0) for i in range(l+1)]
    peak = max(row)
    v = l*peak*peak; den = 9**l
    if peak != row[(l+1)//3] or v > den or 4*v < den:
        ok = False; bad = l; break
check(f"tau = 1/3: mode at floor((l+1)/3) and l*Pr_max^2 in [1/4, 1] for every l <= 1024 (first failure {bad})", ok)
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))

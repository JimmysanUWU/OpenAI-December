"""Round 210: BSD Thm 3.26 / (3.9) with Lemma 3.27: do the chosen parameters fit together?
S = exp(d^.0007), N = exp(d^.00057), 1/eps = log M = e_.9 = exp((log d)^.9), L = log d (infinite in the paper).
Checks (in log-log coordinates, L up to 10^60):
 1. Thm 3.26's hypotheses: log N <= (log S)^a with a = .9 (.00057 < .9 * .0007), and log M, 1/eps subpower at log S.
 2. Lemma 3.27 applied with r = n = N: log R >= C T log(r n M/eps) with T = ceil(10 log(2M)/eps) and R = S holds for
    all L beyond about 7.4e41 (where .00013 L > 2 L^.9 + log(10C)), i.e. for infinite d, for any fixed C.
 3. Control: raising N's exponent to .0007 (no gap to S) makes the inequality fail for every L.
"""
import math
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def loglog_S(L): return 0.0007*L
def loglog_N(L, eN=0.00057): return eN*L
def logM(L): return math.exp(L**0.9) if L**0.9 < 700 else float('inf')
def lhs_rhs(L, C=1e6, eN=0.00057):
    # log of RHS = log C + log T + log log(r n M/eps), with T ~ 10 log(2M)/eps and log(2M) ~ e_.9, 1/eps = e_.9
    logT = math.log(10) + 2*L**0.9                     # log(10 * e_.9 * e_.9)
    # log(r n M/eps) = 2 log N + log M + log(1/eps) ; its log is max of the exponents up to log 3
    ll = max(math.log(2) + loglog_N(L, eN), L**0.9 + math.log(2)) + math.log(3)
    return loglog_S(L), math.log(C) + logT + ll
ok1 = 0.00057 < 0.9*0.0007
ok1 &= all(L**0.9 < 0.0007*1e-3*L for L in (1e65, 1e70, 1e80))      # log log M = L^.9 < delta log log S, delta = 1e-3, once L^.1 > 1.4e6
check("Thm 3.26 hypotheses: .00057 < .9 * .0007; log M and 1/eps subpower at log S (delta = 1e-3 from L about 3e61 on)", ok1)
thr = (2/0.00013)**10
ok2 = all(lhs_rhs(L)[0] >= lhs_rhs(L)[1] for L in (1e43, 1e45, 1e50, 1e60))
small = lhs_rhs(1e40)[0] >= lhs_rhs(1e40)[1]
check("Lemma 3.27's log R >= C T log(rnM/eps) holds for large L (C = 10^6)", ok2, f"threshold about {thr:.1e}; holds at 1e40: {small}")
ctrl = not any(lhs_rhs(L, eN=0.0007)[0] >= lhs_rhs(L, eN=0.0007)[1] for L in (1e43, 1e50, 1e60, 1e80))
check("control: N = exp(d^.0007) leaves no room", ctrl)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")

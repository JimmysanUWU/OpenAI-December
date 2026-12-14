"""Round 66: quantitative steps of AC thm:maxwellconstruct (L9661-9833).

1 Entropy of a sparse integer correction: for an integer Z with E Z^2 <= A
  and P(Z != 0) = q, H(Z) <= H_bin(q) + q(C + ln(1 + A/q)) with
  C = ln(sum_{j != 0} 1/(1+j^2)) = ln(pi coth pi - 1), as the cross-entropy
  argument with law proportional to (1+j^2)^{-1} gives. Tested on random
  laws (light, heavy, one- and two-sided); the worst slack is below 1e-3,
  so the constant is close to sharp.
2 Coarse labels: X uniform in a large box of R^d, G orthogonal, Y = G X;
  predicting Y from the lower corner of X's unit cube errs by at most
  sqrt(d) in Euclidean norm, mean square per coordinate <= 1/3,
  and the block index of side 2^i changes with frequency O(2^{-i/2}),
  with the paper's split: displacement > 2^{i/2} has probability
  <= E D^2 / 2^i, otherwise the output is within 2^{i/2} of a block
  boundary (probability <= 2 * 2^{-i/2}).
  Control: a non-orthogonal G with norm 8 makes the mean square error per
  coordinate grow, so orthogonality is what bounds it uniformly in n.
3 Fine labels: with RMS difference r = 2^{-2R-i}, threshold
  t = 2^{-R-(R+i)/2} and block side 2^{-R}, Chebyshev gives
  r^2/t^2 = 2^{-R-i} <= 2^{-(R+i)/2}, boundary proximity 2t/2^{-R} =
  2 * 2^{-(R+i)/2}, and the coding cost O(R) * 2^{-(R+i)/2} is at most
  C e^{-ci} uniformly in R.
"""
import numpy as np, math
rng = np.random.default_rng(66)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
C = math.log(math.pi/math.tanh(math.pi) - 1)
def H(p): p = p[p > 0]; return float(-(p*np.log(p)).sum())
def hb(q): return 0.0 if q in (0, 1) else -q*math.log(q)-(1-q)*math.log(1-q)
c1 = True; worst = -1e9
J = np.arange(-400, 401)
for trial in range(3000):
    kind = trial % 4
    if kind == 0: w = rng.random(len(J))**8
    elif kind == 1: w = 1/(1+np.abs(J))**rng.uniform(2.05, 4)
    elif kind == 2: w = np.exp(-np.abs(J)*rng.uniform(0.01, 3)); w[J < 0] *= rng.random()
    else: w = np.where(np.abs(J) <= rng.integers(1, 50), 1.0, 0.0)
    q = rng.uniform(0.001, 0.999)
    w[J == 0] = 0; w = w/w.sum()*q; w[J == 0] = 1-q
    A = float((w*J**2).sum())
    lhs = H(w); rhs = hb(q) + q*(C + math.log(1+A/q))
    c1 &= lhs <= rhs + 1e-9; worst = max(worst, lhs - rhs)
check(f"1 H(Z) <= H_bin(q) + q(C + ln(1+A/q)), C = ln(pi coth pi - 1) = {C:.4f} (3000 laws, worst slack {worst:.2e})", c1)

def coarse(d, i, G, n=200000):
    X = rng.uniform(0, 2**12, size=(n, d)); Y = X @ G.T
    pred = np.floor(X) @ G.T
    D = Y - pred
    blk_true = np.floor(Y/2**i); blk_pred = np.floor(pred/2**i)
    return (D**2).mean(), np.abs(D).max(axis=1).max(), (blk_true != blk_pred).mean()
c2 = True; ctrl = True; rows = []
for d in (2, 4, 8):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    for i in (2, 4, 6, 8, 10):
        ms, mx, fr = coarse(d, i, Q)
        bound = ms/2**i + 2*2**(-i/2)
        c2 &= ms <= 1/3 + 0.01 and fr <= bound + 0.01
        rows.append((d, i, fr, bound))
    Gbad = Q*8
    msb, _, _ = coarse(d, 4, Gbad)
    ctrl &= msb > 4
check("2 orthogonal G: mean square correction per coordinate <= 1/3 (uniform cube), block-change frequency <= E D^2/2^i + 2*2^(-i/2) for d = 2, 4, 8 and i = 2..10", c2)
check("2' control: G of norm 8 gives mean square per coordinate > 4, so orthogonality is needed", ctrl)
c3 = True
for R in range(0, 40):
    for i in range(0, 40):
        r = 2.0**(-2*R-i); t = 2.0**(-R-(R+i)/2); side = 2.0**(-R)
        cheb = r**2/t**2; prox = 2*t/side
        c3 &= cheb <= 2.0**(-(R+i)/2) + 1e-300 and abs(prox - 2*2.0**(-(R+i)/2)) < 1e-12*prox
        c3 &= (R+1)*2.0**(-(R+i)/2) <= 2*math.exp(-0.3*i)
check("3 fine labels: Chebyshev 2^(-R-i) <= 2^(-(R+i)/2), boundary 2*2^(-(R+i)/2), coding O(R)2^(-(R+i)/2) <= 2e^(-0.3 i) for all R, i < 40", c3)
print("ALL PASS" if ok else "SOME FAIL")

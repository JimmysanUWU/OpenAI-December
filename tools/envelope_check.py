"""Round 137: AC section A7 (lem:Aenvelope): entropy maximization gives the soft sum,
short decompositions, Euler identity and gradient limits on rays. C, 2026-12-14."""
import math
import numpy as np
rng = np.random.default_rng(137)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))
def soft(w, xs):
    xs = np.asarray(xs, float); m = xs.max()
    return m + w * math.log(np.sum(np.exp((xs - m) / w)))
hb = lambda t: 0.0 if t <= 0 or t >= 1 else -t * math.log(t) - (1 - t) * math.log(1 - t)

# 1. max_t {t a + (1-t) b + w h(t)} = soft_w(a, b), attained at t = e^{a/w}/(e^{a/w}+e^{b/w})
ok1 = True
ts = np.linspace(0, 1, 200001)
H = np.where((ts > 0) & (ts < 1), -ts * np.log(np.clip(ts, 1e-300, 1)) - (1 - ts) * np.log(np.clip(1 - ts, 1e-300, 1)), 0.0)
for trial in range(200):
    a, b = rng.normal(size=2) * 3; w = rng.uniform(0.05, 4)
    vals = ts * a + (1 - ts) * b + w * H
    tstar = math.exp(a / w) / (math.exp(a / w) + math.exp(b / w)) if abs(a - b) / w < 600 else (1.0 if a > b else 0.0)
    ok1 &= abs(vals.max() - soft(w, [a, b])) < 1e-6 and abs(ts[vals.argmax()] - tstar) < 1e-3
check("1 max over t of ta+(1-t)b+w h(t) is soft_w(a,b), at t = e^{a/w}/(e^{a/w}+e^{b/w})", ok1)

# 2. binary entropy bound for multiplicities: n h(k/n) - log(n+1) <= log C(n,k) <= n h(k/n)
ok2 = True; worst = 0.0
for n in (10, 100, 1000, 5000):
    for k in range(0, n + 1, max(1, n // 37)):
        lc = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
        ok2 &= lc <= n * hb(k / n) + 1e-9 and lc >= n * hb(k / n) - math.log(n + 1) - 1e-9
        worst = max(worst, (n * hb(k / n) - lc) / n)
check("2 n h(k/n) - log(n+1) <= log binom(n,k) <= n h(k/n): the entropy bound is exact per unit of scale", ok2, "max deficit per unit %.4f" % worst)

# 3. M equal terms: soft_w of M copies of a is a + w log M; w = W(S) + lambda covers both H and norm increases
ok3 = all(abs(soft(w, [a] * M) - (a + w * math.log(M))) < 1e-9 for w in (0.3, 1.0, 2.5) for a in (-2.0, 0.0, 5.0) for M in (1, 2, 7, 1000))
check("3 soft_w of M equal values = value + w log M", ok3)

# 4. Euler identity and sublinearity for a homogeneous convex function at differentiability points
ok4 = True
Q = rng.normal(size=(4, 4)); Q = Q @ Q.T + 0.5 * np.eye(4)
L = rng.normal(size=(5, 4))
def p(x): return math.sqrt(x @ Q @ x) + max(L @ x)
def grad(x, h=1e-6): return np.array([(p(x + h * e) - p(x - h * e)) / (2 * h) for e in np.eye(4)])
for trial in range(200):
    x = rng.uniform(0.1, 2, size=4)
    if sorted(L @ x)[-1] - sorted(L @ x)[-2] < 1e-3: continue
    gr = grad(x)
    ok4 &= abs(gr @ x - p(x)) < 1e-5
    ok4 &= all(gr[i] <= p(np.eye(4)[i]) + 1e-5 for i in range(4))
check("4 grad p(x).x = p(x) and each gradient coordinate <= p(e_i) (sublinear, homogeneous)", ok4)

# 5. gradient coordinates at differentiability points near a ray tend to the value on the ray, even at a kink
l1 = np.array([1.0, 2.0, 0.0]); l2 = np.array([1.0, -1.0, 3.0])          # p = max(l1.x, l2.x): kink along e_1
pk = lambda x: max(l1 @ x, l2 @ x)
ok5 = True; devs = []
for eps in (1e-1, 1e-2, 1e-3, 1e-4):
    for trial in range(20):
        y = rng.normal(size=3); x = np.array([1.0, 0, 0]) + eps * y
        if abs(l1 @ x - l2 @ x) < 1e-12: continue
        g = l1 if l1 @ x > l2 @ x else l2                                   # gradient where differentiable
        devs.append(abs(g[0] - pk(np.array([1.0, 0, 0]))))
        ok5 &= abs(g @ x - pk(x)) < 1e-12
check("5 at a kink containing the ray e_1 the gradient's e_1 coordinate still equals p(e_1) (Euler + bounded gradients)", ok5 and max(devs) < 1e-12)

print("ALL PASS" if ok_all else "SOME FAIL")

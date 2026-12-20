"""Round 166: RH §8.8 (Definition 8.38 traces of loops, (8.22), (8.23), recovery of quaternionic coordinates,
the group G of (8.24)).

The model: colors at M are unit quaternions (I = i, B, C, ...), t(word) = 2 Re(product), rightmost step first.
Checks:
 1. (8.22) t(U)t(V) = t(UV) + t(UV^{-1}); |t| <= 2; backtracks have trace 2 and cancel (2t(U) = 2t(UV) for V = V^{-1}).
 2. (8.23) t(B^{-1} I B I^{-1}) < 2 exactly when B is not in C, and 1 - 2<h,h> = <IBI^{-1}, B> = t(B^{-1}IBI^{-1})/2.
 3. recovery from traces alone: with <x,y> = t(x y^*)/2 computed only from traces of words, i = I, j = h/sqrt<h,h>,
    every color gets coordinates <w,1>, <w,i>, <w,j>, <w,ij>; the recovered colors reproduce the traces of 300 random
    words, B lands in C + R_{>0} j, and the true colors are a conjugate of the recovered ones by a complex unit
    (uniqueness up to U(1) at M).
 4. the d'Alembert/Fricke control: for B in C (commuting with I) the recovery breaks down (<h,h> = 0).
"""
import random
import numpy as np
random.seed(166); rng = np.random.default_rng(166)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)
def qmul(a, b):
    a1, b1, c1, d1 = a; a2, b2, c2, d2 = b
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2])
def qconj(a): return np.array([a[0], -a[1], -a[2], -a[3]])
def runit():
    v = rng.normal(size=4); return v/np.linalg.norm(v)
ONE = np.array([1., 0, 0, 0]); I = np.array([0., 1, 0, 0])
def evalw(word, gens):
    """word: list of (name, +-1), rightmost step first: product = g_last ... g_first"""
    p = ONE
    for name, e in word:
        g = gens[name] if e == 1 else qconj(gens[name])
        p = qmul(g, p)
    return p
def t(word, gens): return 2*evalw(word, gens)[0]
def inv(word): return [(n, -e) for n, e in reversed(word)]
def rword(names, k): return [(random.choice(names), random.choice([1, -1])) for _ in range(k)]

ok1 = True
for _ in range(2000):
    gens = {'I': I, 'B': runit(), 'C': runit()}
    U = rword(list(gens), random.randint(0, 6)); V = rword(list(gens), random.randint(0, 6))
    ok1 &= abs(t(U, gens)*t(V, gens) - (t(V + U, gens) + t(inv(V) + U, gens))) < 1e-9   # UV: V first
    ok1 &= abs(t(U, gens)) <= 2 + 1e-12
    W = [('B', 1)]; bt = W + inv(W)
    ok1 &= abs(t(bt, gens) - 2) < 1e-12 and abs(t(U + bt, gens) - t(U, gens)) < 1e-9
report("(8.22) trace identity, |t| <= 2, backtracks have trace 2 and cancel", ok1)

ok2 = True
for _ in range(2000):
    Bq = runit() if random.random() < 0.8 else np.array([np.cos(a := rng.uniform(0, 6.3)), np.sin(a), 0, 0])
    gens = {'I': I, 'B': Bq}
    tc = t([('I', -1), ('B', 1), ('I', 1), ('B', -1)], gens)     # B^{-1} I B I^{-1}, rightmost first
    h2 = Bq[2]**2 + Bq[3]**2
    ok2 &= (tc < 2 - 1e-12) == (h2 > 1e-12)
    ok2 &= abs((1 - 2*h2) - tc/2) < 1e-9
report("(8.23): t(B^-1 I B I^-1) < 2 iff B not in C, and 1 - 2<h,h> = t/2", ok2)

def recover(names, gens, trials=300):
    """recover coordinates of the colors from traces only"""
    T = lambda w: t(w, gens)
    ip = lambda x, y: T(inv(y) + x)/2          # <x,y> = t(x y^*)/2 with words; y^* = reversal
    # linear combinations of words: list of (coef, word)
    def ipc(X, Y): return sum(a*b*ip(x, y) for a, x in X for b, y in Y)
    one = [(1.0, [])]; Iw = [(1.0, [('I', 1)])]; Bw = [(1.0, [('B', 1)])]
    c0, c1 = ipc(Bw, one), ipc(Bw, Iw)
    h = Bw + [(-c0, []), (-c1, [('I', 1)])]
    hh = ipc(h, h)
    if hh < 1e-12: return None
    jw = [(a/np.sqrt(hh), w) for a, w in h]
    ijw = [(a, w + [('I', 1)]) for a, w in jw]   # the word I*j: j first, then I (rightmost step first)
    basis = [one, Iw, jw, ijw]
    rec = {}
    for nm in names:
        G = [(1.0, [(nm, 1)])]
        rec[nm] = np.array([ipc(G, bvec) for bvec in basis])
    return rec, hh
ok3 = True; conj_ok = True
for _ in range(60):
    gens = {'I': I, 'B': runit(), 'C': runit(), 'D': runit()}
    rec, hh = recover(['I', 'B', 'C', 'D'], gens)
    ok3 &= np.allclose(rec['I'], I, atol=1e-9) and abs(rec['B'][3]) < 1e-9 and rec['B'][2] > 0
    ok3 &= all(abs(np.linalg.norm(rec[n]) - 1) < 1e-9 for n in rec)
    for _ in range(300):
        w = rword(list(gens), random.randint(1, 7))
        ok3 &= abs(t(w, gens) - t(w, rec)) < 1e-8
    # find complex unit c with c rec c^-1 = gens
    B, Br = gens['B'], rec['B']
    # c = cos a + i sin a; conjugation rotates the (j, ij) plane by 2a
    ang = np.arctan2(B[3], B[2]) - np.arctan2(Br[3], Br[2])
    c = np.array([np.cos(ang/2), np.sin(ang/2), 0, 0])
    for n in gens:
        conj_ok &= np.allclose(qmul(qmul(c, rec[n]), qconj(c)), gens[n], atol=1e-8)
report("recovery from traces: I = i, B in C + R>0 j, unit colors, traces of 300 random words reproduced (60 tuples)", ok3)
report("uniqueness: true colors = c (recovered) c^-1 for a complex unit c", conj_ok)
gens = {'I': I, 'B': np.array([np.cos(0.7), np.sin(0.7), 0, 0])}
report("control: B in C gives <h,h> = 0, no second quaternionic direction", recover(['I', 'B'], gens) is None)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)

"""Round 221: RH §3.4.34 (flow theorem, Defs 3.104-3.106, Rules 1-3 and products), the RH location the Sha paper
cites most (27 times).
Classical model of a flow on one axis: independent input desks X_i (random symbols) with ports at real starts p_i;
"ready" is modelled by a witness copy of each input far behind its port (at -L). A configuration is a list of
(position, signal), a signal being a function of the inputs; its pressure is the cut integral
P = int I(signals left of t ; signals right of t) dt (for one symbol on a set S this is (max S - min S) H, the
one-dimensional width times the entropy). The joint increment of a list of exact observations (signal, depth) is
Q = P(inputs + observations) - P(inputs); the witness terms cancel.
Checks (random inputs on alphabets of size 2-3, random signals, 300 cases each):
 1. Rule 1: Q >= 0, Q = 0 for the empty list, invariant under reordering and common translation, homogeneous of
    degree one under dilation of starts and depths, and jointly convex in starts and depths (midpoint test); one read
    of a signal at depth one from start zero gives its entropy.
 2. Rule 2: adjoining observations cannot decrease Q; a read at depth d of a signal determined by signals already
    held at depths >= d (and their inputs) is free.
 3. Rule 3: moving a ready input X earlier by s > 0 and adding an exact read of X at its original start increases Q
    by exactly s H(X).
 4. Def 3.106: replacing inputs with a common start by their product desk preserves Q for every list of reads.
Controls: without the witnesses (inputs not ready) Rule 3 fails; with a non-submodular cut function in place of the
mutual information (the square of the joint entropy of the right side) convexity fails.
"""
import itertools, math, random
random.seed(221)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def H(d): return -sum(p*math.log(p) for p in d.values() if p > 0)
class World:
    def __init__(self, k):
        self.sizes = [random.choice([2, 3]) for _ in range(k)]
        self.dists = []
        for s in self.sizes:
            w = [random.random() + 0.05 for _ in range(s)]; t = sum(w); self.dists.append([x/t for x in w])
        self.points = list(itertools.product(*[range(s) for s in self.sizes]))
        self.prob = [math.prod(self.dists[i][x[i]] for i in range(k)) for x in self.points]
    def Hsig(self, sigs):
        if not sigs: return 0.0
        out = {}
        for x, p in zip(self.points, self.prob):
            key = tuple(f(x) for f in sigs); out[key] = out.get(key, 0) + p
        return H(out)
    def I(self, A, B): return self.Hsig(A) + self.Hsig(B) - self.Hsig(A + B)
def inp(i): return lambda x, i=i: x[i]
def pressure(W, config, witness=True, cut=None, L=50.0):
    cfg = list(config)
    if witness: cfg += [(-L, inp(i)) for i in range(len(W.sizes))]
    pos = sorted(set(p for p, _ in cfg)); tot = 0.0
    for a, b in zip(pos, pos[1:]):
        left = [f for p, f in cfg if p <= a]; right = [f for p, f in cfg if p >= b]
        tot += (b - a) * (cut(W, left, right) if cut else W.I(left, right))
    return tot
def Q(W, starts, obs, **kw):
    base = [(starts[i], inp(i)) for i in range(len(starts))]
    return pressure(W, base + list(obs), **kw) - pressure(W, base, **kw)
def rand_signal(W):
    k = len(W.sizes); c = [random.randint(0, 2) for _ in range(k)]; m = random.choice([2, 3])
    return lambda x, c=c, m=m: sum(ci*xi for ci, xi in zip(c, x)) % m
ok1 = True; ent_ok = True
for _ in range(300):
    W = World(random.randint(1, 3)); k = len(W.sizes)
    starts = [random.uniform(-2, 2) for _ in range(k)]
    obs = [(random.uniform(-2, 3), rand_signal(W)) for _ in range(random.randint(1, 3))]
    q = Q(W, starts, obs); ok1 &= q >= -1e-9 and abs(Q(W, starts, [])) < 1e-12
    ok1 &= abs(Q(W, starts, obs[::-1]) - q) < 1e-9
    c = random.uniform(-3, 3); ok1 &= abs(Q(W, [s + c for s in starts], [(d + c, f) for d, f in obs]) - q) < 1e-9
    lam = random.uniform(0.2, 3); ok1 &= abs(Q(W, [lam*s for s in starts], [(lam*d, f) for d, f in obs]) - lam*q) < 1e-8
    s2 = [random.uniform(-2, 2) for _ in range(k)]; o2 = [(random.uniform(-2, 3), f) for _, f in obs]
    mid = Q(W, [(a+b)/2 for a, b in zip(starts, s2)], [((d1+d2)/2, f) for (d1, f), (d2, _) in zip(obs, o2)])
    ok1 &= mid <= (q + Q(W, s2, o2))/2 + 1e-9
    f = rand_signal(W); ent_ok &= abs(Q(W, [0.0]*k, [(1.0, f)]) - W.Hsig([f])) < 1e-9
check("1. Rule 1: Q >= 0, empty list, reordering, translation, homogeneity, joint convexity", ok1)
check("1b. one read at depth one from start zero is the entropy", ent_ok)
ok2 = True
for _ in range(300):
    W = World(random.randint(1, 3)); k = len(W.sizes); starts = [random.uniform(-1, 1) for _ in range(k)]
    obs = [(random.uniform(-1, 2), rand_signal(W)) for _ in range(random.randint(1, 3))]
    extra = (random.uniform(-1, 2), rand_signal(W))
    ok2 &= Q(W, starts, obs + [extra]) >= Q(W, starts, obs) - 1e-9
    # a function of the signals held at depths >= d, read at d <= min of those depths: free
    d = min(dd for dd, _ in obs) - random.uniform(0, 1)
    fs = [f for _, f in obs]; g = lambda x, fs=fs: tuple(h(x) for h in fs)
    ok2 &= abs(Q(W, starts, obs + [(d, g)]) - Q(W, starts, obs)) < 1e-9
check("2. Rule 2: adjoining observations cannot decrease Q; a determined read at depth d is free", ok2)
ok3 = True; ctrl3 = False
for _ in range(300):
    W = World(random.randint(1, 3)); k = len(W.sizes); starts = [random.uniform(-1, 1) for _ in range(k)]
    obs = [(random.uniform(-1, 2), rand_signal(W)) for _ in range(random.randint(0, 2))]
    i = random.randrange(k); s = random.uniform(0.1, 1.5)
    new_starts = list(starts); new_starts[i] -= s
    q0 = Q(W, starts, obs); q1 = Q(W, new_starts, obs + [(starts[i], inp(i))])
    ok3 &= abs((q1 - q0) - s * W.Hsig([inp(i)])) < 1e-9
    if abs((Q(W, new_starts, obs + [(starts[i], inp(i))], witness=False) - Q(W, starts, obs, witness=False)) - s * W.Hsig([inp(i)])) > 1e-6: ctrl3 = True
check("3. Rule 3: moving a ready input earlier by s with a read at its old start adds exactly s H(X)", ok3)
ok4 = True
for _ in range(300):
    W = World(3); p0 = random.uniform(-1, 1); starts = [p0, p0, random.uniform(-1, 1)]
    obs = [(random.uniform(-1, 2), rand_signal(W)) for _ in range(random.randint(1, 3))]
    base = [(p0, lambda x: (x[0], x[1])), (starts[2], inp(2))]
    Pw = lambda cfg: pressure(W, cfg)
    qprod = (Pw(base + obs) - Pw(base))
    ok4 &= abs(qprod - Q(W, starts, obs)) < 1e-9
check("4. product desk: grouping inputs with a common start preserves Q", ok4)
check("control: without witnesses (inputs not ready) Rule 3 fails", ctrl3)
sq = lambda W, A, B: W.Hsig(B)**2
bad = 0
for _ in range(300):
    W = World(2); f = rand_signal(W)
    a = [(random.uniform(0, 2), f), (random.uniform(0, 2), inp(0))]; b = [(random.uniform(0, 2), f), (random.uniform(0, 2), inp(0))]
    qa = Q(W, [0, 0], a, cut=sq); qb = Q(W, [0, 0], b, cut=sq)
    qm = Q(W, [0, 0], [((x[0]+y[0])/2, x[1]) for x, y in zip(a, b)], cut=sq)
    if qm > (qa + qb)/2 + 1e-9: bad += 1
check("control: a non-submodular cut function breaks convexity", bad > 0, f"({bad} of 300)")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")

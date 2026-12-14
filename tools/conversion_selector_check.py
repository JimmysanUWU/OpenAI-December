#!/usr/bin/env python3
"""Round 148: Nov 24 paper, compressor.tex, Theorem 12.1 (thm:conversion),
and ATG's use of its discretization and selector check (ATG L1367,
L3033-3060, L3093).  Thm 12.1 had one reader (C, node T0).

 1  upward rounding: z >= b/|b|_p coordinatewise and |z|_p <= 1 + g |1|_p
 2  dual norm: max of sum w_e d_e over w >= 0, |w|_q <= R is R t, t^2 = sum q d^2
 3  ATG's net: a finite net in the nonnegative q-ball of radius lambda with
    q-mesh <= eps gives supply value >= (lambda - eps) t, while
    sqrt(J)|v|_p <= lambda - 2 eps gives demand value <= (lambda - 2 eps) t
    whenever sum p d^2 <= J sum q d^2
 4  t > 0: at every flattening-rank point (a cut), a spanning tree has a
    crossing edge, so sum over the tree of d_e >= 1
 5  widths: u = ceil(|b|_p/(hB)) copies dominate b; |c|_q^2 <= H'|b|_p^2 + C0
    with c = v + us, |v|_q <= uhBR and the explicit C0; control: with no
    gap (rho^2 = H') the excess grows with |b|
 6  selector check: on a connected supply graph, assignments of selector
    lists to edges that agree at every party are exactly the global
    sequences; control: a disconnected graph admits more
"""
import itertools, math, random
import numpy as np

rnd = random.Random(148)
ok_all = True
def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name)

def norm(x, m): return math.sqrt(sum(a * a / w for a, w in zip(x, m)))

def check_rounding():
    ok = True
    for _ in range(2000):
        k = rnd.randint(1, 6); p = [rnd.uniform(0.2, 3) for _ in range(k)]
        b = [rnd.randint(0, 40) for _ in range(k)]
        if not any(b): continue
        nb = norm(b, p); g = rnd.choice([0.1, 0.03, 0.01])
        z = [math.ceil(x / nb / g - 1e-12) * g for x in b]
        ok &= all(zz >= x / nb - 1e-12 for zz, x in zip(z, b))
        ok &= norm(z, p) <= 1 + g * norm([1] * k, p) + 1e-12
    report("1 upward rounding: z >= b/|b|_p and |z|_p <= 1 + g|1|_p in 2000 cases", ok)

def check_dual():
    ok = True
    for _ in range(500):
        k = rnd.randint(1, 6); q = [rnd.uniform(0.2, 3) for _ in range(k)]
        d = [rnd.uniform(0, 2) for _ in range(k)]; R = rnd.uniform(0.5, 3)
        t = math.sqrt(sum(qq * dd * dd for qq, dd in zip(q, d)))
        w = [R * qq * dd / t for qq, dd in zip(q, d)]
        ok &= abs(sum(a * b for a, b in zip(w, d)) - R * t) < 1e-9 and norm(w, q) <= R + 1e-9
        for _ in range(50):
            x = [rnd.random() for _ in range(k)]; s = norm(x, q)
            x = [a * R / s for a in x]
            ok &= sum(a * b for a, b in zip(x, d)) <= R * t + 1e-9
    report("2 dual norm: the optimum R t is attained at w = R q d / t and never exceeded", ok)

def check_net():
    ok = True; cases = 0
    for _ in range(200):
        k = rnd.randint(1, 3); q = [rnd.uniform(0.5, 2) for _ in range(k)]
        lam = rnd.uniform(1, 2); eps = 0.1
        # grid net with q-mesh <= eps: coordinate step h with h * |1|_q <= eps
        h = eps / norm([1] * k, q)
        steps = int(lam * max(math.sqrt(x) for x in q) / h) + 2
        net = [tuple(i * h for i in c) for c in itertools.product(range(steps), repeat=k)]
        net = [u for u in net if norm(u, q) <= lam]
        for _ in range(20):
            d = [rnd.uniform(0, 2) for _ in range(k)]
            t = math.sqrt(sum(a * b * b for a, b in zip(q, d)))
            best = max(sum(a * b for a, b in zip(u, d)) for u in net)
            ok &= best >= (lam - eps) * t - 1e-9; cases += 1
    # demand side: Cauchy-Schwarz under the Rayleigh inequality
    for _ in range(2000):
        kd, ks = rnd.randint(1, 4), rnd.randint(1, 4)
        p = [rnd.uniform(0.2, 2) for _ in range(kd)]; q = [rnd.uniform(0.2, 2) for _ in range(ks)]
        dd = [rnd.uniform(0, 2) for _ in range(kd)]; ds = [rnd.uniform(0.01, 2) for _ in range(ks)]
        t = math.sqrt(sum(a * b * b for a, b in zip(q, ds)))
        J = sum(a * b * b for a, b in zip(p, dd)) / t ** 2 * rnd.uniform(1, 1.5)   # Rayleigh holds
        eps = 0.05; lam = max(rnd.uniform(1, 3) * math.sqrt(J), 3 * eps)   # lambda > 2 eps, as in ATG
        v = [rnd.random() for _ in range(kd)]; s = norm(v, p)
        v = [a * (lam - 2 * eps) / math.sqrt(J) / s for a in v]
        ok &= sum(a * b for a, b in zip(v, dd)) <= (lam - 2 * eps) * t + 1e-9
    report("3 ATG's net: supply value >= (lambda - eps) t in %d cases; demand value <= (lambda - 2 eps) t under the Rayleigh inequality in 2000" % cases, ok)

def check_tree():
    ok = True; graphs = 0
    for _ in range(300):
        n = rnd.randint(2, 7)
        # random spanning tree
        edges = [(i, rnd.randrange(i)) for i in range(1, n)]
        for r in range(1, n):
            for A in itertools.combinations(range(n), r):
                A = set(A)
                cross = sum(1 for a, b in edges if (a in A) != (b in A))
                ok &= cross >= 1
        graphs += 1
    report("4 every nontrivial cut crosses every spanning tree (%d trees), so sum over the tree of d_e >= 1 at flattening-rank points and t > 0" % graphs, ok)

def check_widths():
    ok = True; worst = -1e9; ctrl_growth = []
    for _ in range(300):
        kd, ks = rnd.randint(1, 4), rnd.randint(1, 4)
        p = [rnd.uniform(0.2, 2) for _ in range(kd)]; q = [rnd.uniform(0.2, 2) for _ in range(ks)]
        H = rnd.uniform(0.5, 3); Hp = H * rnd.uniform(1.05, 1.5)
        R = (math.sqrt(H) + math.sqrt(Hp)) / 2
        hB = rnd.choice([10, 40, 100]); s = rnd.randint(1, 5)
        one_q = norm([1] * ks, q)
        rho = R + s / hB * one_q
        if rho >= math.sqrt(Hp): continue        # paper takes the selector fraction small enough
        C0 = rho ** 2 * hB ** 2 + rho ** 4 * hB ** 2 / (Hp - rho ** 2)
        for _ in range(30):
            b = [rnd.randint(0, 500) for _ in range(kd)]
            if not any(b): continue
            nb = norm(b, p); u = math.ceil(nb / hB)
            g = 0.01
            z = [math.ceil(x / nb / g - 1e-12) * g for x in b]
            ok &= all(u * hB * zz >= x - 1e-9 for zz, x in zip(z, b))
            # worst supply payload: |v|_q = u hB R, along the direction maximizing |v + us|_q
            v = [u * hB * R * qq / math.sqrt(sum(q)) for qq in q]
            v = [x / norm(v, q) * u * hB * R for x in v]
            c = [x + u * s for x in v]
            nc2 = norm(c, q) ** 2
            ok &= norm(c, q) <= u * hB * rho + 1e-9
            worst = max(worst, nc2 - Hp * nb * nb - C0)
    # control: no gap
    q = [1.0, 1.0]; p = [1.0]; Hp = 4.0; hB = 10
    for nb in [11, 101, 1001, 10001]:
        u = math.ceil(nb / hB); rho = math.sqrt(Hp)
        ctrl_growth.append((u * hB * rho) ** 2 - Hp * nb * nb)
    ok_ctrl = ctrl_growth[-1] > ctrl_growth[0] * 50
    report("5 widths: u hB z dominates b; |c|_q^2 - H'|b|_p^2 - C0 <= %.3g (must be <= 0); control without a gap: excess grows %s" % (worst, ", ".join("%.0f" % x for x in ctrl_growth)), ok and worst <= 1e-6 and ok_ctrl)

def surviving(n, edges, alphabet, u):
    lists = list(itertools.product(range(alphabet), repeat=u))
    count = 0
    for assign in itertools.product(range(len(lists)), repeat=len(edges)):
        good = True
        for v in range(n):
            inc = {assign[i] for i, e in enumerate(edges) if v in e}
            if len(inc) > 1: good = False; break
        if good: count += 1
    return count, len(lists)

def check_selectors():
    ok = True; rows = []
    for edges, n, conn in [([(0, 1), (1, 2)], 3, True), ([(0, 1), (1, 2), (0, 2)], 3, True),
                           ([(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)], 4, True),
                           ([(0, 1), (2, 3)], 4, False)]:
        for alphabet, u in [(2, 1), (2, 2), (3, 1)]:
            cnt, nseq = surviving(n, edges, alphabet, u)
            if conn: ok &= cnt == nseq
            else: ok &= cnt == nseq ** 2
            rows.append(cnt)
    report("6 selector check: on connected graphs surviving assignments = sequences; on the disconnected control they number sequences^2 (counts %s)" % rows, ok)

check_rounding(); check_dual(); check_net(); check_tree(); check_widths(); check_selectors()
print("ALL PASS" if ok_all else "SOME FAIL")

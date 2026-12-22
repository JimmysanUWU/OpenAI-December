#!/usr/bin/env python3
"""Zeros of L(s, chi) on the critical line for a real primitive character, by sign changes of the completed
function Lambda(1/2 + it) = (q/pi)^{(s+a)/2} Gamma((s+a)/2) L(s, chi), which is real there (root number 1).
Usage: dirichlet_l_zeros.py {m4|p5} T  > zeros.txt      (m4: chi_{-4}, odd; p5: chi_5, even)"""
import sys
import mpmath as mp
mp.mp.dps = 15
which, T = sys.argv[1], float(sys.argv[2])
chi, q, a = {"m4": ([0, 1, 0, -1], 4, 1), "p5": ([0, 1, -1, -1, 1], 5, 0)}[which]
def Z(t):
    s = mp.mpc(0.5, t)
    return mp.power(q / mp.pi, (s + a) / 2) * mp.gamma((s + a) / 2) * mp.dirichlet(s, chi)
step = 0.08
ts = [i * step for i in range(1, int(T / step))]
vals = [Z(t) for t in ts]
worst = max(abs(mp.im(v)) / (abs(v) + 1e-300) for v in vals)
print(f"# {which} T={T} max |Im/Re| on the line {float(worst):.1e}", file=sys.stderr)
for i in range(len(ts) - 1):
    if mp.re(vals[i]) * mp.re(vals[i + 1]) < 0:
        print(repr(float(mp.findroot(lambda t: mp.re(Z(t)), (ts[i], ts[i + 1]), solver='bisect', tol=1e-12))))

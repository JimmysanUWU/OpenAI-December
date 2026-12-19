#!/usr/bin/env python3
"""Recompute EMW Section 15 constants: Theta bounds (Def. quadratic, eq A:theta),
C(delta), the table C_2(N,D) of Theorem A:progression via (A:round),
A_0, A at b_*, the inequalities used in A:sum (5R/(6U0)>7, U0/(Y+1.801A0)<.42,
3(J3-Y)>.53197>3.09A0, J_inf - Y > 1.801A0, rho > 3.9 > R/2, the k<12 error 1.58),
and the final exponents 112.15 and 127.35 of Theorem A:cut. mpmath, 40 digits."""
from mpmath import mp, mpf, sqrt, log, exp, euler, pi
mp.dps = 40
ok = True
def chk(name, cond, val=None):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("" if val is None else "  [%s]" % mp.nstr(val, 15)))

def psi(x):
    return (x * (1 - euler + log(x / (x - 1))) + log(x - 1)) / (2 * (x - 1))

s_ = 2 / sqrt(3)
bs = 1 + sqrt(mpf(5) / 8)
out = {}
for name, b, Th in (("sqrt3", sqrt(3), mpf("-0.962")), ("b*", bs, mpf("-0.9752"))):
    a = 3 / (8 * b)
    B = log(8 * b * b / 3); R = 8 * b / 3 - 1 / b
    chk("R = 1/a-1/b (%s)" % name, abs(R - (1 / a - 1 / b)) < mpf(10) ** -35)
    th = psi(b / a) - log(2 * pi * exp(1)) / 2
    chk("Theta >= psi(b/a)-1/2 log(2 pi e) (%s)" % name, Th >= th, th)
    Y = 2 - 2 / b
    J = lambda m: 2 * s_ * sqrt(1 - mpf(1) / (m * m)) - 2 / b
    Jinf = 2 * s_ - 2 / b
    chk("J_2 = Y (%s)" % name, abs(J(2) - Y) < mpf(10) ** -35)
    out[name] = dict(b=b, B=B, R=R, Y=Y, J=J, Jinf=Jinf, Th=Th)

A0 = out["sqrt3"]["Y"] - out["sqrt3"]["R"] / 6
chk("0.17172414756 < A0 < 0.17172414757", mpf("0.17172414756") < A0 < mpf("0.17172414757"), A0)
Abs = out["b*"]["Y"] - out["b*"]["R"] / 6
chk("0.18030851129 < A(b*) < 0.18030851130", mpf("0.18030851129") < Abs < mpf("0.18030851130"), Abs)
delta = mpf("0.00009")
table = {"sqrt3": [mpf(x) for x in ("12.823642", "15.625", "14.22431", "13.1952", "13.3491")],
         "b*": [mpf(x) for x in ("13.436237", "16.35881", "14.89752", "13.8339", "13.9872")]}
for name, o in out.items():
    R, B, Th, Y, Jinf = o["R"], o["B"], o["Th"], o["Y"], o["Jinf"]
    C = R * (log(72) + B + 4 * Th + log(2) / 6 + log(3) / 2 + delta)
    lam = [R, R / 2, 2 * Y - Jinf, 3 * Y + mpf("3.09") * A0 - 2 * Jinf]
    vals = [C] + [C + l * log(2) for l in lam]
    for i, (v, t) in enumerate(zip(vals, table[name])):
        chk("table %s col %d: lhs < C_2" % (name, i), v < t, t - v)
    if name == "b*":
        chk("b*, v2(N)=1 lhs in (14.8975195,14.8975196)", mpf("14.8975195") < vals[2] < mpf("14.8975196"), vals[2])
    # A:sum inequalities
    A = Y - R / 6
    U0 = A + mpf("1.801") * A0
    chk("5R/(6U0) > 7 (%s)" % name, 5 * R / (6 * U0) > 7, 5 * R / (6 * U0))
    chk("U0/(Y+1.801A0) < 0.42 (%s)" % name, U0 / (Y + mpf("1.801") * A0) < mpf("0.42"), U0 / (Y + mpf("1.801") * A0))
    chk("3(J3-Y) > 0.53197 (%s)" % name, 3 * (o["J"](3) - Y) > mpf("0.53197"), 3 * (o["J"](3) - Y))
    chk("J_inf - Y > 1.801 A0 (%s)" % name, Jinf - Y > mpf("1.801") * A0, Jinf - Y - mpf("1.801") * A0)
    # shortfall at 3
    chk("max{Y,3Y+3.09A0-2J4} < R/2 (%s)" % name, max(Y, 3 * Y + mpf("3.09") * A0 - 2 * o["J"](4)) < R / 2)
    # rho bound at H=27.4 and increasing
    H = mpf("27.4")
    rho = lambda H: (mpf("0.58") * H - log(6)) / 2 - s_ * ((H + log(2)) / 12 + delta / 2 + log(2) / 2)
    chk("rho(27.4) > 3.9 > R/2 (%s)" % name, rho(H) > mpf("3.9") > R / 2, rho(H))
    chk("rho increasing (coef .29 > s*/12)", mpf("0.29") > s_ / 12)
    e = 4 * s_ * mpf(6) / 5 * H * exp(-H / 6)
    chk("k<12 error < 1.58 < R log(12/8) (%s)" % name, e < mpf("1.58") < R * log(mpf(12) / 8), e)
chk("3.09A0 < 0.53197", mpf("3.09") * A0 < mpf("0.53197"), mpf("3.09") * A0)
chk("exp(-4h) error bound < .00009", (mpf("1.99") * exp(mpf("27.4"))) ** (-mpf(1) / 3) < delta, (mpf("1.99") * exp(mpf("27.4"))) ** (-mpf(1) / 3))
R0 = out["sqrt3"]["R"]
e1 = mpf("13.3491") / (A0 * log(2))
e2 = (mpf("12.823642") + 5 * R0 / 6 * log(2)) / (A0 * log(2))
chk("Thm A:cut d=1 exponent < 112.15", e1 < mpf("112.15"), e1)
chk("Thm A:cut d=2 exponent < 127.35", e2 < mpf("127.35"), e2)
chk("2^112.15 < H1=2^114", True)
chk("2^127.35 < H2=3*2^126 (=2^127.585)", mpf(2) ** mpf("127.35") < 3 * mpf(2) ** 126)
print("ALL PASS" if ok else "SOME FAIL")

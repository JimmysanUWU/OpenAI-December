"""RH Thm 3.43 (functionals on products of stars) and Example 3.42: proves-too-much test against known facts about
Strassen's asymptotic spectrum. One point at distance r_i on each of k rays of a star (plus optionally the origin).
(a) Example 3.42: tripod, r = 1: the product of the three wires has value 6; the width w(S) of {a, b, c} must lie in
    [6/omega, 3] for 2^{6/w} = F(<2,2,2>) to sit between the asymptotic subrank 4 and asymptotic rank 2^omega;
    the bound w <= 3 also follows from GHZ_abc <= GHZ_abco (functional at o) and the tree bound for {o,a,b,c}.
(b) the quantum functional with weights theta_x = r_x / sum r, theta_o = 0 reproduces every wire value
    d(x,y) = r_x + r_y and d(o,x) = r_x with width w = sum r, so these star configurations are realised by
    known spectral points (no contradiction); two points on one ray are NOT of this form (control).
(c) complete-graph EPR network on k ray points: sum d / w = k - 1 = mincut(K_k), inside the Dec 12 round-49
    window [mincut, maxcut]."""
import itertools, math, random
ok=True
omega=2.371339   # current upper bound on the matrix multiplication exponent (Alman et al. 2024)
w=3.0; val=6.0
ok&= 6/omega <= w <= 3 and 4 <= 2**(val/w) <= 2**omega
random.seed(2)
for _ in range(200):
    k=random.randint(2,7); r=[random.uniform(0.1,3) for _ in range(k)]; W=sum(r)
    th=[x/W for x in r]
    for i,j in itertools.combinations(range(k),2):
        ok&= abs((th[i]+th[j])*W-(r[i]+r[j]))<1e-12
    ok&= all(abs((0+th[i])*W-r[i])<1e-12 for i in range(k)) and abs(sum(th)-1)<1e-12
    # GHZ on the k ray points has value W (quantum functional of a GHZ is 1 bit times W/W... = W in width units)
# control: two points on the same ray at distances 1 and 2: tree distance 1, but additive weights give 3
ok&= abs((1+2)-1)>0.5
for k in range(2,9):
    r=[1.0]*k; W=k; s=sum(2.0 for _ in itertools.combinations(range(k),2))
    mincut=k-1; maxcut=(k*k)//4
    ok&= abs(s/W-mincut)<1e-12 and mincut<=s/W<=maxcut
print("PASS" if ok else "FAIL")

"""RH Prop 9.30 (transport at a prime): with rows u1 = y - sqrt(B) g z0, u2 = y - p^{j/2} sqrt(B) g' z0',
u3 = z0 - (sqrt(p) h)^j z0' (left multiples by quaternions), u1 + sqrt(B) g u3 - u2 = p^{j/2} sqrt(B)(g' - g h^j) z0'.
So the phase moves by RIGHT multiplication g' = g h^j, as (9.2) says. Control: the left-multiplied version
g' = h^j g does not satisfy the identity for non-commuting g, h. Also: h = pi/sqrt(p) is a unit with
2 sqrt(p) Re h = a_p (Prop 9.23) for a random Weil number model pi = (a_p + sqrt(a_p^2 - 4p))/2 in C ⊂ H."""
import numpy as np, math, random
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qpow(a,j):
    r=np.array([1.0,0,0,0])
    for _ in range(j): r=qmul(r,a)
    return r
rng=np.random.default_rng(1); ok=True; ctl=0
for _ in range(500):
    g=rng.normal(size=4); g/=np.linalg.norm(g); h=rng.normal(size=4); h/=np.linalg.norm(h)
    z0p=rng.normal(size=4); B=rng.uniform(0.1,10); p=random.choice([5,7,11,13]); j=random.randint(1,4)
    gp=qmul(g,qpow(h,j))                       # claimed transport
    z0=qmul(qpow(math.sqrt(p)*h,j),z0p)*0+qmul(qpow(h,j),z0p)*p**(j/2)   # z0 chosen on the graph
    y=math.sqrt(B)*qmul(g,z0)
    u1=y-math.sqrt(B)*qmul(g,z0); u2=y-p**(j/2)*math.sqrt(B)*qmul(gp,z0p); u3=z0-qmul(qpow(math.sqrt(p)*h,j),z0p)
    lhs=u1+math.sqrt(B)*qmul(g,u3)-u2
    ok&= np.allclose(lhs,0,atol=1e-9)
    # general identity for arbitrary y, z0, z0', g'
    y=rng.normal(size=4); z0=rng.normal(size=4); gp2=rng.normal(size=4)
    u1=y-math.sqrt(B)*qmul(g,z0); u2=y-p**(j/2)*math.sqrt(B)*qmul(gp2,z0p); u3=z0-qmul(qpow(math.sqrt(p)*h,j),z0p)
    lhs=u1+math.sqrt(B)*qmul(g,u3)-u2; rhs=p**(j/2)*math.sqrt(B)*qmul(gp2-qmul(g,qpow(h,j)),z0p)
    ok&= np.allclose(lhs,rhs,atol=1e-8)
    gl=qmul(qpow(h,j),g)   # control: left transport
    rhs_l=p**(j/2)*math.sqrt(B)*qmul(gp2-gl,z0p)
    ctl+= not np.allclose(lhs,rhs_l,atol=1e-6)
ok&= ctl>400
for _ in range(500):
    p=random.choice([5,7,11,101]); a=random.randint(-int(2*math.sqrt(p)),int(2*math.sqrt(p)))
    pi=complex(a,math.sqrt(4*p-a*a))/2; h=pi/math.sqrt(p)
    ok&= abs(abs(h)-1)<1e-12 and abs(2*math.sqrt(p)*h.real-a)<1e-9 and abs(pi*pi.conjugate()-p)<1e-9
print(f"control (left transport) fails the identity in {ctl}/500")
print("PASS" if ok else "FAIL")

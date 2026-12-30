"""Test of the arithmetic inequality of the paper on Artin L-functions (Hol, Proposition 3.2) on real data.

usage: python3 hol_interval_test.py ZEROS_DIR      (needs numpy and mpmath; ZEROS_DIR = bsd/data)

For intervals D_i = m_i 1_(1,3/2)(e^{-t_i}u) with b_i = m_i e^{-t_i/2} the pair terms depend only on tau = t_i - t_j and
g = g_i g_j^{-1}:   P_ji/d - C_ji = b_i b_j Y_g(tau).   Y is computed twice:
  primes:  Y_g = (log(3/2)/3)(e^{tau/2}+e^{-tau/2})/d - sum_{p unram,k} log p * Prob(Frob^k = g) p^{-k/2} A(tau - k log p)
  zeros:   Y_g = (1/d) sum_rho sum_gamma |psi(gamma)|^2 Re(e^{i gamma tau} chi_rho(g)) + ramified + archimedean/d
A = autocorrelation of e^{-v/2} on (0, log 3/2), |psi|^2 = its Fourier transform.
Then the inequality is tested on lists satisfying the stated hypotheses, with controls that must fail.
"""
import sys, os, math, random
import numpy as np, mpmath as mp
L = math.log(1.5)
def A(y):
    y = np.abs(y); return np.where(y < L, np.exp(-y/2)*(1-np.exp(np.minimum(y, L)-L)), 0.0)
def psi2(g):                                # |int_0^L e^{-v/2+i g v}dv|^2
    return (1+math.exp(-L)-2*math.exp(-L/2)*np.cos(g*L))/(0.25+g*g)
def primes(n):
    s = np.ones(n+1, bool); s[:2] = False; s[4::2] = False
    for i in range(3, int(n**.5)+1, 2):
        if s[i]: s[i*i::2*i] = False
    return np.nonzero(s)[0]
TMAX = 16.5
PR = primes(int(1.6*math.exp(TMAX)))
# --- theta-type completed functions on the line, by the trapezoid rule in log y ---
def line_zeros(coef, expo, kind, T, dps):
    """zeros in (0,T) of int F(e^u) e^{w u} cos(t u) du, F(y)=sum coef[n] exp(-expo(n) y^kind), F(1/y)=y^{2w} F(y)"""
    mp.mp.dps = dps; h = mp.mpf(1)/64; w = {1: mp.mpf(1)/2, 2: mp.mpf(3)/2}[kind]; f = []
    u = mp.mpf(0)
    while True:
        y = mp.e**(kind*u); s = mp.fsum(c*mp.e**(-expo(n)*y) for n, c in coef if expo(n)*y < 2.4*dps+20)
        if u > 1 and abs(s) < mp.mpf(10)**(-dps): break
        f.append(s*mp.e**(w*u)*(mp.mpf(1)/2 if u == 0 else 1)); u += h
    def Z(t):
        c = mp.cos(t*h); a, b = mp.mpf(1), c; tot = f[0]
        for v in f[1:]: tot += v*b; a, b = b, 2*c*b-a
        return tot
    st = mp.mpf('0.1'); out = []; t = st/2; v = Z(t)
    while t < T:
        t2 = t+st; v2 = Z(t2)
        if v*v2 < 0:
            lo, hi, vl = t, t2, v
            for _ in range(40):
                m = (lo+hi)/2; vm = Z(m)
                if vm*vl > 0: lo, vl = m, vm
                else: hi = m
            out.append(float((lo+hi)/2))
        t, v = t2, v2
    return np.array(out)
def load(f): return np.array([float(x) for x in open(f) if x.strip() and x[0] != '#'])
D = sys.argv[1]
class Field: pass
def quadratic(name, chi, q, ram, zf):
    F = Field(); F.name = name; F.d = 2; F.G = ['1', 'c']
    c = np.array(chi)[PR % q]
    F.cls = np.where(c == 1, 0, np.where(c == -1, 1, -1))
    F.power = lambda cl, k: np.where(cl == 1, k % 2, cl); F.size = [1, 1]
    F.ram = [(ram, lambda k: [.5, .5])]
    odd = chi[-1] == -1
    F.types = [(1, load(D+'/zeta_zeros_1500.txt'), [1, 1], (1, 0), 1), (1, load(D+'/'+zf), [1, -1], (0, 1) if odd else (1, 0), q)]
    return F
def s3():
    F = Field(); F.name = 'splitting field of x^3-x-1 (S3, conductor 23)'; F.d = 6; F.G = ['1', 'transposition', '3-cycle']; F.size = [1, 3, 2]
    N = int(PR[-1]); split = np.zeros(N+1, bool)
    for b in range(0, int((4*N/23)**.5)+1):          # principal form a^2+ab+6b^2 represents exactly the split primes (and 23)
        r = int(max(0, 4*N-23*b*b)**.5); a = np.arange((-b-r)//2-1, (-b+r)//2+2, dtype=np.int64); v = a*a+a*b+6*b*b
        v = v[(v >= 0) & (v <= N)]; split[v] = True
    leg = np.zeros(23, int)
    for x in range(1, 23): leg[x] = -1
    for x in range(1, 23): leg[x*x % 23] = 1
    c = leg[PR % 23]; F.cls = np.where(c == -1, 1, np.where(split[PR], 0, 2)); F.cls[PR == 23] = -1
    F.power = lambda cl, k: np.where((cl == 1) & (k % 2 == 0), 0, np.where((cl == 2) & (k % 3 == 0), 0, cl))
    # at 23 inertia is a transposition's group and Frobenius acts trivially on the invariants: coset = inertia, uniform place
    F.ram = [(23, lambda k: [.5, .5/3, 0.])]
    # eta(z)eta(23z)
    M = 700; e = [0]*(M+1)
    for n in range(-40, 41):
        for m in range(-40, 41):
            x = 1+n*(3*n-1)//2+23*(m*(3*m-1)//2)
            if x <= M: e[x] += (-1)**(n+m)
    T = 90.0; s23 = mp.sqrt(23)
    zr = line_zeros([(n, e[n]) for n in range(1, M+1) if e[n]], lambda n: 2*mp.pi*n/mp.sqrt(23), 1, T, 85)
    zc = line_zeros([(n, int(leg[n % 23])*n) for n in range(1, 120) if n % 23], lambda n: mp.pi*n*n/23, 2, T, 60)
    zz = load(D+'/zeta_zeros_1500.txt')
    F.types = [(1, zz, [1, 1, 1], (1, 0), 1), (1, zc, [1, -1, 1], (0, 1), 23), (2, zr, [2, 0, -1], (1, 1), 23)]
    F.info = f'zeros to {T:g}: {len(zc)} for the sign character, {len(zr)} for the 2-dimensional type; first {zc[0]:.6f}, {zr[0]:.6f}'
    return F
def Yprime(F, g, tau, wrong=False):
    v = (L/3)*(math.exp(tau/2)+math.exp(-tau/2))/F.d; k = 1
    while k*math.log(2) < tau+L:
        lo, hi = np.searchsorted(PR, [math.exp((tau-L)/k), math.exp((tau+L)/k)]); p = PR[lo:hi].astype(float); cl = F.cls[lo:hi]
        ok = cl >= 0; pw = F.power(cl, k)
        if wrong: pw = np.where(ok, 0, -1)       # control: Frobenius label forgotten
        w = (pw == g) & ok
        v -= float(np.sum(np.log(p[w])*p[w]**(-k/2)*A(tau-k*np.log(p[w]))))/F.size[g]; k += 1
    return v
def arch(F, tau):
    x = np.linspace(tau-L, tau+L, 4001); a = A(tau-x); h = x[1]-x[0]
    e = np.sum(a*np.exp(-x/2)/(1-np.exp(-2*x)))*h; o = np.sum(a*np.exp(-1.5*x)/(1-np.exp(-2*x)))*h
    return e, o
def Yzero(F, g, tau, mod=None):
    tot = 0; e, o = arch(F, tau)
    for i, (dim, z, chi, (dp, dm), q) in enumerate(F.types):
        s = 2*float(np.sum(psi2(z)*np.cos(z*tau)))
        if mod: s += mod(i, tau)
        tot += chi[g]*(s+dp*e+dm*o)/F.d
    for p, law in F.ram:
        k = 1
        while k*math.log(p) < tau+L:
            tot += math.log(p)*law(k)[g]*p**(-k/2)*float(A(tau-k*math.log(p))); k += 1
    return tot
def tail(F, g):         # crude bound for the truncated zeros: |psi|^2 <= (1+sqrt(2/3))^2/g^2, density log(q (T/2pi)^dim)/2pi
    r = 0
    for dim, z, chi, _, q in F.types:
        T = z[-1]; r += abs(chi[g])*2*3.3/(2*math.pi)*(math.log(q)+dim*(math.log(T/(2*math.pi))+1))/T/F.d
    return r
# ---------------------------------------------------------------------------------------------------------------------
def admissible(t):
    lo, hi = math.log2(t**3), math.log2(2*math.exp(t/2)); return [2.0**k for k in range(math.ceil(lo), math.floor(hi)+1)]
def form(ts, bs, gs, F, Y, mul):
    return sum(bs[i]*bs[j]*Y(mul(gs[i], gs[j]), ts[i]-ts[j]) for i in range(len(ts)) for j in range(i))
def run(F):
    print('==', F.name, '| degree', F.d); 
    if hasattr(F, 'info'): print('  ', F.info)
    rng = random.Random(1); worst = 0
    print('   tau    label          from primes   from zeros   difference   bound for the zeros left out')
    for tau in (3.0, 4.7, 6.2, 8.1, 10.4, 12.9, 14.6, 16.0):
        for g in range(len(F.G)):
            a, b = Yprime(F, g, tau), Yzero(F, g, tau)
            assert abs(a-b) <= tail(F, g)+1e-6, (tau, g, a, b)
            if tau in (3.0, 8.1, 16.0): print(f'   {tau:5.1f}  {F.G[g]:13s} {a:12.6f} {b:12.6f}   {a-b:10.6f}   {tail(F,g):.4f}')
    grid = np.arange(3, TMAX-.45, .01)
    tab = np.array([[Yprime(F, g, t) for t in grid] for g in range(len(F.G))])
    i = np.unravel_index(tab.argmin(), tab.shape)
    print(f'   min of Y over 3 <= tau <= {grid[-1]:.1f}, all labels: {tab.min():.4f} at tau={grid[i[1]]:.2f}, {F.G[i[0]]};  max {tab.max():.4f}')
    bad = [Yprime(F, 0, t, wrong=True) for t in (4., 8., 12., 16.)]
    print('   control, Frobenius label forgotten: Y =', ' '.join(f'{x:.2f}' for x in bad), '(grows like -e^{tau/2})')
    return tab, grid
def main():
    Fs = [quadratic('Q(i)', [0, 1, 0, -1], 4, 2, 'zeros_L_chi_m4_T300.txt'), quadratic('Q(sqrt 5)', [0, 1, -1, -1, 1], 5, 5, 'zeros_L_chi_p5_T300.txt'), s3()]
    for F in Fs: F.tab, F.grid = run(F)
    print('\n== The inequality: smallest value of sum_{j<i}(P/d - C) / (1 + sum_{i>0} t_i b_i^2), prime side only')
    rng = random.Random(7)
    for F in Fs[:2]:
        best = 0; Yt = lambda g, tau: F.tab[g][int(round((tau-3)/.01))]
        for trial in range(200000):
            n = rng.randint(1, 4); ts = [16.0]
            for _ in range(n):
                room = 16+TMAX-.5-ts[-1]-3
                if room <= 0: break
                ts.append(round(ts[-1]+3+rng.random()*min(room, 4), 2))
            ms = [rng.choice(admissible(t)) for t in ts]; bs = [m*math.exp(-t/2) for m, t in zip(ms, ts)]; gs = [0]+[rng.randrange(2) for _ in ts[1:]]
            q = form(ts, bs, gs, F, Yt, lambda a, b: a ^ b); r = q/(1+sum(t*b*b for t, b in list(zip(ts, bs))[1:]))
            if r < best: best, arg = r, (ts, [round(b, 3) for b in bs], gs)
        print(f'   {F.name}: {best:.5f} over 200000 lists, at t={arg[0]}, b={arg[1]}, labels={arg[2]}')
    print('\n== Controls on the zero side for Q(i): plant a wrong divisor and use long lists (gaps >= 3)')
    F = Fs[0]; z1 = F.types[1][1][0]
    def W(ts, bs, sg, mod):       # d*W with labels chosen by sign: sum over j<i plus diagonal, via the zeros
        tot = 0
        for i, (dim, z, chi, _, q) in enumerate(F.types):
            c = bs*(np.array(chi)[sg]); 
            amp = np.array([abs(np.sum(c*np.exp(1j*np.mod(g*ts, 2*np.pi))))**2 for g in z[:200]])
            w = psi2(z[:200]).copy()
            if mod == 'pole' and i == 1: w[0] = -w[0]
            tot += 2*np.sum(w*amp)
        return tot/F.d
    print('   order -1 instead of +1 at the first zero of L(chi_-4), t_i in step with it, b_i = 10/t_i:')
    print('   intervals   log(t_N/t_1)   true zeros: W-ratio     planted pole: W-ratio')
    for N in (10, 100, 1000, 10000):
        per = 2*math.pi/z1; k0 = math.ceil(16/per); step = math.ceil(3/per); ts = per*(k0+step*np.arange(N)); bs = 10/ts; sg = np.zeros(N, int)
        den = 1+np.sum(ts*bs*bs)
        print(f'   {N:8d}   {math.log(ts[-1]/ts[0]):10.2f}   {W(ts,bs,sg,None)/den:18.4f}   {W(ts,bs,sg,"pole")/den:22.4f}')
    print('   first zero of L(chi_-4) moved to real part 0.6 (with its mirror images): Y_1(tau) dips without bound')
    def mod(i, tau):
        if i != 1: return 0.
        def ps(s): return (1-mp.e**(-(s)*L))/s
        s = mp.mpc(.6, z1); M = lambda u: (1-mp.mpf(1.5)**(-u))/u        # int_1^{3/2} v^{-u} dv/v
        # pair rho, 1-conj(rho): 2 Re over the quadruple of M(1-rho) conj(M(conj rho)) type products
        a = M(1-s)*M(s); q = 2*mp.re(a*mp.e**((s-.5)*tau))+2*mp.re(a*mp.e**((.5-s)*tau))
        return float(q)-2*float(psi2(z1)*math.cos(z1*tau))
    for c in (10, 20, 40, 60):
        ts = np.arange(c, c+1.1, .02); print(f'      tau near {c}: min Y_1 = {min(Yzero(F,0,t,mod) for t in ts):.3f}   (true zeros {min(Yzero(F,0,t) for t in ts):.3f})')
main()

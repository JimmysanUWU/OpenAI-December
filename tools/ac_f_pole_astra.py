"""Adelic comparison F9-F13. Run with Python 3 and mpmath. No source files needed.

Finite diagnostics only. The row formulas retain eta-free factors, common
to both matrices at fixed tau. The order check uses integer numerators.
"""
from itertools import product
import mpmath as m


def d(x, n):
    return min(x % n, (-x) % n)


def orders():
    # f2=i/n, w2=j/n. Include ties and degenerate coordinates.
    # v0+v1 = [D(2f2+1/2)^2+D(2w2+1/2)^2]/2
    #          -2D(f2+1/2)^2 + 1/12.
    count = ties = 0
    for n in (12, 48, 192, 768):
        t = n//2
        for i, j in product(range(n), repeat=2):
            a, b = d(i+j, n), d(i-j, n)
            s = min(a, b)**2 + (t-max(a, b))**2
            assert 2*s == d(2*i+t, n)**2 + d(2*j+t, n)**2
            ties += a == b
            count += 1
    print('column orders:', count, 'pairs,', ties, 'ties')


def block(tau, z, w):
    e = lambda x: m.exp(2*m.pi*m.j*x)
    q = m.exp(m.pi*m.j*tau)
    u = w[0]+tau*w[1]
    theta = lambda x: -m.jtheta(1, m.pi*x, q)
    rows = []
    for sign in (1, -1):
        factor = e(2*sign*w[1]*z + w[1]*u)/theta(z)**2
        rows.append([factor*m.jtheta(j, 2*m.pi*(z+sign*u), q*q)
                     for j in (3, 2)])
    g = m.matrix(rows)
    predicted = e(2*w[1]*u)*theta(2*z)*theta(2*u)/theta(z)**4
    assert abs(m.det(g)/predicted-1) < m.mpf('1e-65')
    return g


def near_zero():
    m.mp.dps = 125
    # Im(tau) > 0. Define the doubled nome via q*q, including its phase.
    delta = m.mpc('0.00001', '-0.00002')
    norm = lambda a: max(sum(abs(a[i, j]) for j in range(2)) for i in range(2))
    for tau in (m.j, m.mpc('0.21', '0.74'), m.mpc('-0.14', '1.63')):
        z = (1+tau)/5
        rows = []
        reference = None
        for power in (5, 16, 64, 160):
            tests = []
            for direction in ((1, 0), (0, 1), (1, 1), (2, -3)):
                w = [m.ldexp(m.mpf(x), -power-1) for x in direction]
                a, b = block(tau, z, w), block(tau, z+delta, w)
                right, wrong_side = a**-1*b, b*a**-1
                if reference is None:
                    reference = m.det(right)
                assert abs(m.det(right)-reference) < m.mpf('1e-65')
                tests.append((norm(right-m.eye(2))/abs(delta),
                              norm(wrong_side-m.eye(2))/abs(delta)))
            rows.append(tuple(map(max, zip(*tests))))
        assert rows[-1][0] < 2*rows[0][0]
        assert rows[-1][1] > m.mpf('1e40')*rows[0][1]
        print('tau', m.nstr(tau, 4), 'max over four directions')
        for j, name in enumerate(('paper', 'side reversed')):
            print(' ', name, *(m.nstr(row[j], 6) for row in rows))


def mask():
    # The mask must work on every sheet and for all values of the exit index.
    count = 0
    for n in (2, 4, 8):
        for u in range(1, n, 2):
            for a, b, shift, alpha in product(range(n), repeat=4):
                y, x = (a+shift) % n, (u*b+shift-alpha) % n
                assert (y-x) % n == (a+alpha-u*b) % n
                count += 1
    print('scalar mask identities:', count)


if __name__ == '__main__':
    orders()
    near_zero()
    mask()

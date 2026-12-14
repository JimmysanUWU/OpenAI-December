"""AC G9 and H5. Exact checks using the standard Python library."""
from itertools import product


def cayley_readings():
    # C=[[1,-i],[1,i]], g=C T^4 C^{-1}, reading precomposition by g^t.
    # e=1 for the forward loop and e=-1 for the inverse loop.
    for b in range(1, 6):
        n = 1 << b
        mask = n-1
        h = n//2
        for e in (1, -1):
            # Keys record all of old hot wire and high bits of new hot wire.
            # Each key should occur exactly 4 times (kernel of multiplication by 2i).
            hits0 = bytearray(n*n*h*h)
            hits1 = bytearray(n*n*h*h)
            for a, c, d, f in product(range(n), repeat=4):
                x, y = -2*e*(c+f), 2*e*(a+d)
                A, C, D, F = (a+x)&mask, (c+y)&mask, (d-x)&mask, (f-y)&mask
                assert ((a^A) | (c^C) | (d^D) | (f^F)) & 1 == 0
                assert ((A+D-a-d) | (C+F-c-f)) & mask == 0
                hits0[((a*n+c)*h+A//2)*h+C//2] += 1
                hits1[((d*n+f)*h+D//2)*h+F//2] += 1
            assert min(hits0) == max(hits0) == min(hits1) == max(hits1) == 4
        print('width', b, '| inputs per loop', n**4,
              '| both directions and both wires | shared bits 2 | fresh', 2*b-2)


def bracket():
    # Superdiagonal entries sqrt(i*(d-i)) attain the proposed sharp coefficient.
    for d in range(2, 129):
        w = [i*(d-i) for i in range(d+1)]
        comm_sq = sum((w[i+1]-w[i])**2 for i in range(d))
        assert comm_sq*d*(d*d-1) == 12*sum(w)**2
    print('nilpotent equality cases: ranks 2 through 128')


if __name__ == '__main__':
    cayley_readings()
    bracket()

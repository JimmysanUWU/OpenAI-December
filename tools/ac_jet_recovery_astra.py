"""AC C12. Finite jet check, including repeated and boundary zeros.
Uses exact rational arithmetic. Polynomials are in ascending order.
"""
from fractions import Fraction as F


def multiply(x, root):
    return [z - root*t for z, t in zip([0]+x[:-1], x)]


def recover(y, root):
    m = len(y)
    x = [F(0)]*m
    if abs(root) <= 1:
        for j in reversed(range(m-1)):
            x[j] = y[j+1]+root*x[j+1]
    else:
        for j in range(m):
            x[j] = (x[j-1]-y[j])/root if j else -y[j]/root
    return x


def rank(rows):
    rows = [row[:] for row in rows]
    r = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        value = rows[r][j]
        rows[r] = [x/value for x in rows[r]]
        for i in range(r+1, len(rows)):
            if rows[i][j]:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def check(m, roots):
    errors = []
    for j in range(m):
        basis = [F(i == j) for i in range(m)]
        x = basis
        for a in roots:
            x = multiply(x, a)
        for a in reversed(roots):
            x = recover(x, a)
        errors.append([x-y for x, y in zip(x, basis)])
    return rank(errors)


if __name__ == '__main__':
    for m in (2, 5, 12, 24, 48):
        for a in (F(0), F(-1), F(1), F(1, 2), F(999, 1000), F(1001, 1000)):
            assert check(m, [a]) == int(abs(a) <= 1)
        roots = [F(1, 2), F(1, 2), F(-1), F(1001, 1000)]
        loss = check(m, roots)
        assert loss <= 3
        # Exact inverse for w-1/2 applied to the first basis vector.
        assert multiply([F(-2**(j+1)) for j in range(m)], roots[0]) == [1]+[0]*(m-1)
        print('modes', m, '| rank lost', loss, '| naive inverse norm at least', 2**m)

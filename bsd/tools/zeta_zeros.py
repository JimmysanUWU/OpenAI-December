"""Write the ordinates of the first N zeros of zeta (mpmath), one per line, for rh_3_24_leading_term.py.
Usage: zeta_zeros.py N OUT   (N = 1500 takes about 3 minutes)"""
import sys, mpmath
mpmath.mp.dps = 20
with open(sys.argv[2], "w") as f:
    for n in range(1, int(sys.argv[1]) + 1):
        f.write(repr(float(mpmath.zetazero(n).imag)) + "\n")

"""Round 45: does RH Chs. 6-11 ever put honest linear structure (a basis, inner product, Gram matrix, trace) on the
abstract band register? Usage: python3 -I rh_honest_register_audit.py RH.txt
Classifies every hit of basis/orthonormal/inner product/Gram/trace in lines 28000-52000 (Chs. 6-11) by the object
named in a +-2 line window: sections (honest Riemann-Roch spaces), real parameter spaces (widths, tangent spaces,
axes, Gaussian test columns, R^m), flag traces (Def 6.81, intrinsic: integral of ranks), quaternion/Frobenius
coordinates, lattice of a fixed field. Prints the rest for reading by hand.
"""
import re, sys
L = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
hit = re.compile(r'orthonormal|inner product|Gram|choose a basis|choosing a basis|a basis of|basis of|trace of')
cats = [('sections', r'section|line bundle|Riemann'), ('parameter', r'width|tangent|axis|axes|wall|direction|R\^|\bRm\b|Gaussian|random|column|covector|spectator|capacit'),
        ('flag trace', r'flag|level|join|τ \(|trace of the positive'), ('quaternion/Frobenius', r'quaternion|Frobenius|πl|Hermitian'),
        ('number field', r'over Q|subgroup|integer cube|isogeny|field')]
counts = {c: 0 for c, _ in cats}; counts['other'] = 0; other = []
for i in range(27999, min(52000, len(L))):
    if hit.search(L[i]):
        win = ' '.join(L[max(0, i - 2): i + 3])
        for c, pat in cats:
            if re.search(pat, win):
                counts[c] += 1; break
        else:
            counts['other'] += 1; other.append((i + 1, L[i].strip()[:120]))
print(counts)
for n, t in other:
    print(f"  L{n}: {t}")
reg = sum(1 for i in range(27999, min(52000, len(L))) if hit.search(L[i]) and re.search(r'register|band', ' '.join(L[max(0,i-1):i+2])))
print("hits with 'register' or 'band' within one line:", reg)

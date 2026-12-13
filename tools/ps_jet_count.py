"""Check the jet count in PS prop:contact-uniform exactly:
C(R+h-1,h) - C(R-e+h-1,h) <= e*C(R+h-2,h-1) <= D0*C(R+h-2,h-1), with the second binomial 0 when R <= e,
and that the left side equals the number of monomials of degree in [R-e, R-1] in h variables."""
from math import comb
ok=True; n=0
for h in range(1,9):
    for R in range(1,80):
        for e in range(0,12):
            left=comb(R+h-1,h)-(comb(R-e+h-1,h) if R>e else 0)
            direct=sum(comb(j+h-1,h-1) for j in range(max(0,R-e),R))
            ok&= left==direct and left<=e*comb(R+h-2,h-1); n+=1
print(f"{n} cases (h<=8, R<80, e<12): jet quotient count matches and is at most e*C(R+h-2,h-1): {ok}")

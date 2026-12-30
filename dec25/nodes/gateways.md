# Gateways and common choices: S1 17.6, S3 87.1, S3 83.8

## S1 17.6 (a gateway to the Dec 19 RH paper)

**Statement.** For a pencil on a curve and each large N one can choose a number field K₀(N), two registers, one Gaussian lift and a finite list of scales, so that restricting to one common cut C_z gives an operation S_z on tests that respects order, shifts, dilations and joins of flags, keeps pair laws, and
keeps heights and local charges in the iterated limit.

**What it is.** It is not a quotation of the RH paper H. It redoes H §§6.29–6.40 for pencils (general genus), and calls H's lemmas where the proof is unchanged: H 6.85(2), 6.87, 6.101, 6.103–6.146, Prop 6.111, Prop 6.128 and Thm 4.41.

**Points looked at.**
- *Order of choices.* N, then the finite list of scale tuples, then the comparison lists, then K₀(N), then the lift; the cut depends on the tuple only. A test may depend on N and no uniformity in the inner limit is claimed. Whether every later use in S1 §§18–47 respects this order was not checked.
- *New geometry.* The jet row bounds and the contact lemma replace H's computations by ones on a curve of genus g, with T = N^{100(g+1)} and Λ = T·N^{−2−g/2+o(1)}.
- *Lower and upper rank bounds.* Both are proved at the same cut, so the law is recovered from equality. No gap seen.

*Status: read with proof. With S1 15.12 it is one of the two largest routes to H, but not the only other one: 29 statements of S1 under 26.3 cite H. So 26.3 inherits H's status in `bsd/PROOF_MAP.md`.*

## S3 87.1 (one system for everything)

**Statement.** The primaries, marks, sequences and auxiliary objects can be built in one model with the same W at every place, and finitely many further semiabelian varieties with a finite list of maps may be added *at the outset*.

**Points looked at.**
- *What is fixed first.* The index category of tests, one free ultrafilter, the width b, one matching over all prime powers, and a finite diagram of varieties and maps. Everything later is built inside this choice.
- *Is it chosen with the answer in mind?* For the part used by 26.3, no: it does not mention orders, leading coefficients, Ш or c_v. For elliptic samples 87.1 also includes an auxiliary twist of rank zero, which belongs to the route to Theorem 1.2. S4 uses the same system for its Theorem 1.2 and for 26.3, which it must, because δ is read in one model. The varieties S4 lists (A with its factors, and the auxiliary curve y² = x³ − 25x)
  are finitely many and known at the start.
- *Maps.* A geometric map acts by its integral Betti matrix, the same for every coefficient prime. Relations among maps lift because finite coefficients detect them.
- *A hypothesis that is not used here.* 87.1 cites S3 86.4. For elliptic samples of positive rank, 86.4 assumes marks that are full at one prime and a nonzero real period determinant. Theorem 26.3 puts no point marks on G, so this does not enter.

*Status: read with proof, and so are S3 24.2, 26.5 and 26.6 on which it rests. S2 39.2 is at "statement", and S1 53.1 has [its own page](paper_I_sections.md).*

## S3 83.8 (the local coordinates c_v)

**Definition.** At ∞, c_∞ is the Betti–de Rham comparison s ↦ s ⊗ Re q_∞(u) + I_x s ⊗ Im q_∞(u). At p, c_p is the jet comparison followed by the inverse of the p-adic period map on G. Both use one rational basis of Lie(G).

**Points looked at.**
- *Nothing global is assumed.* Each c_v is defined from G over Q_v alone. That they come from one arithmetic map is the content of 26.3 and is not in the definition.
- *Why the product over v means something.* Changing the rational basis multiplies every c_v by the same rational matrix. Passing to integral charts changes c_p by a p-adic unit matrix at good p.

*Status: read with proof.*

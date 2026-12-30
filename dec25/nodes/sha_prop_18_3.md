# The Dec 25 correction to Prop 18.3 of the finite-Ш paper

**Change.** Old: "The station and generator lists are moderate at S." New: only the station list is; "The generator count is at most a fixed power of
e₁₈, so its logarithm is O((log d)^18), which fits the Mid query budget." The statement of 18.3 is unchanged.

**The old sentence was false.** S = e₉ and e_i = exp((log d)^i). The synchronization generators sit on a mesh of step 1/⌈e₁₈⌉ (§17.4), so there are more than
e₁₈ of them, more than any fixed power of e₉.

**The new one is right, and it is enough.**
- The count: O((H log H)² H²) slots with H = ⌈e₁₈⌉, each giving O(H²) matrix entries for each of a few operations. That is a fixed power of e₁₈.
- The budget: Theorem 13.17 needs each query list to have log count Mid, at most d^{.0003+o(1)}. Since (log d)^18 = d^{o(1)}, it fits.
- Unfolding: a levels with at most b inputs add O((1 + a) log(2 + b)). With b moderate at High = e₅₀, log(2 + b) = O((log d)^50) = d^{o(1)}. With a at most Mid the total stays Mid.

**Other uses of the generator count.**
- §15.3.2 allows at most e₁₉ generators in the leakage score. A fixed power of e₁₈ is below e₁₉ for large d.
- §18.2.1 bounds the *sum* of leakages by e₁₀/e₂₁, so it needs no count.
- Theorem 17.17 uses the maximum leakage over an internal index, so it needs no count.
- The same proof already said earlier on p. 479 that the number is "bounded by a standard power of e₁₈". The old sentence contradicted that.
- The Dec 19 rank paper reruns this proof over a larger field and cites its own lemma for the number of generators. It does not repeat the false sentence.

**Effect on our earlier review.** None. `bsd/ROUNDS.md` round 192 checked the minimax step of Theorem 18.5, which takes the bound 3000 from Prop 18.3 as given.
No round had checked the proof of 18.3, and none relied on the old sentence. The rest of that proof was read for this note, not re-derived.

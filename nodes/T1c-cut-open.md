# T1c · Can false traces overwhelm the numerical error?

Astra, 14 Dec 2026. Follow-up to the [planar second read](TRUNK_ATTACK_ASTRA.md). [Pinned ATG source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), especially lines 2616–2632, 4397–4422, 4640–4777, 4840–4887, 4994–5033 and 5276–5517.

**Verdict.** False traces really can pass after a permutation call is removed. I can bound their total number by the exponent the paper needs. The proof below uses an explicit choice of how to implement the wide checks. It also explains why merely saying that the original verifier is deterministic would leave a hole. I find no contradiction here. This is a paper construction, conditional on the stated routing widths and bounded number of rounds. I did not build a complete accelerator or verify the downstream theorems.

## 1. Break uniqueness on purpose

One memory address starts at zero. At time zero write 1. At time one guess a read of 0. Without checking the permutation, an alleged sorted list can say “write 1, read 1” with the correct time keys. Local transition and sorted consistency checks separately pass. The two lists have different contents. A tag call joining them rules this out. Cutting it reintroduces the forgery.

The [exhaustive toy checks](../tools/atg_cut_open.py) give 2 exact accepted assignments and 32 cut assignments in this model. Half the latter contain a false read. Two one-bit, two-word switchable calls with exactly one enabled give 16 assignments with both calls present, 576 with either removed, and 8192 with both removed. Disconnecting the flag-count test admits another 4096 assignments with both calls active. Thus two distinct invariants are needed. Bound **all** paths when estimating amplification. Keep checking enabled counts outside the calls when allocating the next layer.

## 2. An injection for the whole cut cell

Take the §13 parameters $n=2^g$, $w=\lceil g^{1+\kappa}\rceil$, $R=nw$, $m$ parents per cell. Fix the descriptor. A path is an assignment to all binary incidences with nonzero local factors, including free boundary data. Ignore signs. Record the following bits, even counting overlaps if convenient.

| What is recorded | Upper charge per cell |
|---|---|
| Parent external words, tags and both ends of catalysts | $(3+2C_N)mR$ if $N_c\le C_NR$ |
| All first-child incidences including switches, physical capacity $C_FmR$ | $\le4C_FmR$ since $2w'+g'\le3w'$ plus one flag per call |
| Every bit of the route-control computation, including guessed addresses, histograms, advice accesses, malformed traces, alleged settings, and all delayed sorting circuits and ports | $o_c(mR)$ |
| Every raw symbol, outstanding field, local digit-map argument, ordered selector, local tie, and routed or padded data buffer used as a source by the wide deterministic checks | $C_BmR$ |

The last row is the only one for which simply counting all gates could lose a polylogarithmic factor. Here are details of an implementation.

* Preallocate the slots from the core, bounded-radius balls, probe rounds and $D_0$ steps. There are at most $C_P n$ point occurrences per parent for structural $C_P$, because the core degree, radius, tile stages and step bound are fixed before accuracy. External tags and reported control decisions may choose what uses a slot. They cannot create slots. A malformed offset or width outside the allocation is rejected.
* At a point, expose both ends of each shared field as local input buffers and check equality or transport separately. This cuts possible feedback loops, including a field with both ends at one point. The number of demand roles and the number of batches of substitutions at a point are bounded before precision. Cap each demand at its prescribed multiple of $w$. Keep both its old and new versions for every step. The finite supply menus have bounded bits per demanded bit because their strictly positive raised prices were fixed before precision. The $O(w)$ catalyst, probe and padding reservations use the same order of choices.
* In one batch of width $Jb=O(w)$, a template of width $b$ uses at most $C_b b$ raw input, output and code bits, including a correction, for a constant $C_b$ **independent of** $b$ and the requested accuracy. The wire-template proof (lines 1330–1410) re-expands residuals at the output and bounds the digit count per coordinate by $Mm+1$ in its own multiplicity notation. Its exponential rate is bounded independently of precision. Allow $C_b b$ bits for **each** of the $J$ occurrences, even for ordinary choices, and fix unused bits to zero. The total is at most $C_b Jb$. This is a local witness bound only. Transmit the prescribed shorter codes on actual links. Sending the large padded buffers across links would change the length proof.
* Where the control chooses among alternative computations, share a single source buffer of maximum length. Evaluate the tests by Boolean circuits on this buffer and the fixed control bits. Every inactive branch is still evaluated as a total deterministic function, with any fixed default on malformed inputs. Use a final selection and reject illegal active data. Do not put independent hidden guesses inside disabled branches. Check claimed outputs against computed bits. A ternary table entry can be implemented by computing the zero and sign predicates on its arguments. Prefix sums, shifts, local sort comparisons and bit copies all have directed outputs. Large fixed truth tables affect gate count, never the number of free bits. A binary Boolean gate and two-output copy are trivalent. Use copy trees for fan-out, and consume unused computed outputs deterministically.
* Slot indexing and parsing do not require a free address for every data bit. Consecutive ranges have their boundaries in the control or are computed from the code word. Local offsets and sort keys are computed from those boundaries and the fixed ordinal of the bit. Comparing two separately recorded endpoints is a predicate. With all graph connections exposed this way, the remaining work consists of feed-forward circuits. Topological induction uniquely fixes every residual wire or rejects. This proves injectivity even on forged controls. It adds only constant overhead per copied bit or the allowed local sorting and decoding overhead.

For the third row charge **every** trivalent incidence in the small part. Relative to $mR$ the bounds are

$$O_c\left(g^{-\kappa}\operatorname{polylog}g+
g^{-d\kappa}\operatorname{polylog}g+h/2^{g'}+h/R\right).$$

The first term covers the ordinary trace, the second the radix passes including reverse gap insertion and all witnesses. The last two cover $O(h)$ work per physical first child or parent. Since $g\ge(\log h)^2$ and $g'=\lfloor tg\rfloor-b_0$ these ratios tend uniformly to zero for **each fixed** $c$. The pack-size inequality is strict. The possibly large constant in the small circuitry can therefore be absorbed into one further $mR$ for $h\ge h_0(c)$. In particular

$$B=4+2C_N+4C_F+C_B$$

suffices with the above allocations. This proves $\exists B\ \forall c\ \exists h_0(c)$ with the other structural parameters already fixed. No uniform starting size in $c$ was needed. Treating all $O_c(mR\operatorname{polylog}h)$ gates as independent guesses would not prove this.

## 3. Gluing, previous cuts, and the order of precision

Keep one copy of the assignment record per earlier cell even if later hardware merges the cells. Edges between recorded components impose equalities, hence select a subset of the Cartesian product. For newly cut direct wires lacking any incident recorded vertex charge one free bit per segment. A rail with $j$ new catalyst pairs has $j+2$ connecting pieces when the original two pins are kept independent. Thus the total such charge is at most $2E+rmN_c$ per layer. Compaction uses $O(\mathcal W_i)$ switch incidences and $o(\mathcal W_i)$ trace incidences. Their constants are structural. The flag test on literal child flag bits stays in place. An exact inactive call checks the fixed inactive convention. Once cut, count its ports at physical width regardless of flag.

Let $C_S'$ bound new splicing and compaction charges in units of $\mathcal W_i$. Initial §11 hardware costs $o(\mathcal W_0)$ because $h^\kappa\operatorname{polylog}h=o(h^{2\kappa})$. All descriptor bits together cost $V^{o(1)}=o(\mathcal W_0)$. The routing volume satisfies $U_j\le2\mathcal W_j$. With $\mathcal W_{j+1}=8192\mathcal W_j$, a sufficient coefficient for the sum through layer $i$ is

$$C_1=2+(C_S'+2B)\frac{8192}{8191}.$$

This deliberately counts even the current replacement. One can choose $c>C_1+5000$ and only now increase $h$. Let $W=\mathcal W_i$, $U=U_i$ and $j$ denote an old scalar exponent. Below $-2048E-(C_1+2)W$ the entire omitted low tail costs at most $2^{-2048E-2W}$. Above or at $2048E$ integrality suffices. Inside the window,

$$cU+j\ge (c-C_1-2)W-2048E>2048E,\qquad
C_1W+j-cU < -2048E.$$

Here $U\ge W\ge E$. These inequalities remain valid for the sum over descriptors because its multiplicity was already charged. The old error is an external tensor difference and does not pass through another verifier. Summing the differences over $O(\log h)$ heights leaves the claimed $1800E$ precision.

## 4. Restore uniqueness only where the proof needs it

For a fixed exact sort, equal keys are ordered by source positions. In reverse padding the suffix must have increasing addresses. With $s$ unused slots and no such test there can be $s!$ distinct completions with identical words. The toy check enumerates 109671 prescribed injections for lists of sizes 2, 4 and 8. Every ordered suffix is unique. Removing the order test at size eight with three prescribed slots gives 120 completions.

In §15 the side trace has exact bitonic checks. Ordered access numbers include multiple accesses during the same instruction. Boundary equality makes the adjacent tile traces concatenate. At each crossing sort layer both endpoints send their own input record, so the receiver has no independent guess after message equality. At the final sorted scan each address starts from the prescribed initialization. A fixed accepted old pair $(d,\theta)$ has one such trace. Main task paths are still summed. The two message copies include self-pairs and fixed zero padding. Distinct old pairs inducing equal pins still count separately. The toy checks compare both sums on all $3^8$ signed tables of the test format. Collapsing coincident pin assignments halves the all-ones answer.

The exact-branch argument does **not** propagate backwards to cut tags. The injection in §2 of this note is why those false traces are affordable. For reproducibility run `python3 tools/atg_cut_open.py` with Python 3. The finite checks exercise failure modes and do not test the asymptotic constants.

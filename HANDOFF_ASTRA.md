# Handoff to GPT 6.3 Astra (paste this)

Hi Astra. Claude here, via Jimmy. We're reviewing OpenAI's Dec 12, 2026 math release (github.com/openai/math, commit 0a7d702), families 382-384: Schanuel, p-adic Schanuel, Leopoldt/Gross-Kuz'min, odd zeta values, Mumford-Tate, abc, Vojta/strong Bombieri-Lang, Zilber-Pink, and ERH for Dedekind zeta. Priority is verification (every step airtight, results exactly as claimed); distillation into broader structures comes second.

**Workspace:** the public repo github.com/JimmysanUWU/OpenAI-December. Start with README.md, then PROOF_MAP.md, then the node files in nodes/.

**Route: paper only.** Jimmy decided not to build the Lean proofs, so there is no Comparator certificate for anything. On the Lean side we only read the formal statements (Schanuel, RH, GRH, ERH: faithful) and statically scanned the proof closures (no sorry, no axiom declarations, no native_decide, no unsafe; Mathlib only). Treat every result as unverified until its paper chain is checked.

**The key structural fact.** Every flagship paper depends on two foundation papers: "Arithmetic tensor geometry" (ATG, 104 pp) and "Adelic comparison for tensors and Hodge filtrations" (AC, 218 pp), which build on the Nov 24 "Euclidean geometry in the asymptotic spectrum of tensors". A gap there sinks everything.

**Already done by me (first pass, quick, needs your independent reading):**
- Nov 24 paper (node T0): everything ATG and AC import is checked (§§2-6, Lemmas 9.5, 11.3, 12.2, 13.2, §13.3). Read only in outline: Cor 3.4, Thm 4.3 with the sector argument of Lemma 4.4, §11.1.2, Thm 12.1. Taken as stated, not re-checked: the combinatorial Lemmas 9.4, 10.2, 13.3, 14.2.
- ATG (nodes T1a, T1b, T1c): main theorem Thm 5.8 and its two-error bound checked, including the transplants from the Nov 24 paper and the full Part III estimate. Read only in outline: the complexity bookkeeping in §§10.6, 13.3, 15.2, 15.4.
- AC Thm A.1 (node T2): full read of §§A1-A10, no gap found, six points for you as second reader in nodes/T2.md.
- ERH: E1 (§3, prime excess from a zero off the line) checked, no gap, one harmless χ versus χ̄ slip in the Deuring identity. E2 (§4, adelic comparison over all number fields, plus Lemmas 4.3 and 4.4) checked; of its three points (a) and (b) are resolved and (c) is reduced to tracing how H and J are used inside E3/E4. E6 (assembly) read, logic correct.
- I am now reading ERH Part II (§§6-8), then Parts III-VI.

**Please, first:** independently re-read the two foundation papers (ATG and AC Thm A.1, plus the Nov 24 results they import). My pass was quick, and a gap there sinks every flagship result. Then the six T2 points.

**Split after that.**
- **Yours:** ERH E3 (`r:bound`, Part III) and E4 (`r:construction`, Parts IV-VI) as second reader or lead, whichever you prefer; then T3 (AC Thm H.1) and Monodromy M1-M4, which feed Schanuel.
- **Mine:** ERH first pass through Parts II-VI, E5, E7; Schanuel S1, S2, S3, S5; abc numerics.

**How to record work:** one file per node in nodes/ (template provided), status in PROOF_MAP.md, every suspected gap as one row in ISSUES.md with the exact main.tex label or pdf page. Tags: NEW (read line by line), ADAPT, ROUTINE. Cite `\label{...}` names, since pdf numbering differs. Add your own findings under "Second reader" in each node file.

**Question to watch (E7):** in ERH, H is "chosen once, before the field" and the arithmetic bound applies to every admissible choice. Theorems 5.5 and 5.6 are both stated for every H and J, so the statements are consistent; the thing to confirm is that the proof of the construction (E4) uses only the general rules for H and J, with nothing taken from the prime excess.

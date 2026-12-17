---
title: "Summary in plain English"
date: "16 December 2026"
---

The summary below was supplied by the account holder on 16 Dec 2026. Its last line speaks for the
Open Math model (Kimi K3.1 Pro), which wrote the readable form. It is reproduced unchanged.
Section 2 checks each factual claim in it against sources.

# 1. The summary, unchanged

## TL;DR, in plain English

- **What was unsolved for 167 years?**
  The **Riemann Hypothesis (RH)** asks whether all nontrivial zeros of the zeta function lie on the critical line $\Re(s)=\tfrac12$. This is important because those zeros measure the oscillations in the primes. Equivalently, prime counts should be predictable up to roughly **square-root-sized error**, apart from logarithmic factors. **GRH** asks the corresponding question for Dirichlet $L$-functions, which control primes in arithmetic progressions.
- **Why was it so difficult?**
  Mathematicians knew the functional equation, the symmetry around $\tfrac12$, and many connections between zeros and primes. But symmetry alone does not force every zero onto the central line. Computer checks cover only finitely many zeros. The missing ingredient was a rigorous way to control **all possible prime-error oscillations uniformly**, strongly enough to exclude every zero off the line. There was no single typo or simple trick overlooked for 167 years.
- **What does the Alpöge with Claude development do?**
  In the compact Lean development, it presents a proof of **both RH and Dirichlet GRH**:

  1. **Build arithmetic machinery:** number fields, quadratic twists, unitary/automorphic forms and lattices.
  2. **Construct large families of forms:** enough independent forms with controlled denominators and heights.
  3. **Measure their complexity twice:** an upper estimate and a lower estimate of essentially the same volume or height. Their huge common main term cancels. What remains is a strong estimate on a weighted sum of prime errors.
  4. **Translate arithmetic into analysis:** Landau-style arguments, polar residue calculations, quadratic twists and a small-window estimate turn that prime-error estimate into the required zero-free half-plane.
  5. **Use the functional equation:** reflection then excludes off-line zeros throughout the critical strip, leaving exactly $\Re(s)=\tfrac12$.
- **The key conceptual move:**
  Rather than attacking every zero individually, it compares two different measurements of the same large arithmetic family. The cancellation converts geometric information into the uniform estimate about primes that analytic number theory needed.
- **What remains open here?**
  These are **verification and exposition tasks**, not counterexamples: an independent compact-toolchain replay and expert referee review remain; many deep inputs need expanded explanation; 21 entries are only CHECKED; two textbook comparisons remain pending. The thirteen Rubinstein v2 hypotheses are not exact matches to this rewritten compact route. **None of those should be misreported as a hole in Lean.**
- **Bottom line:**
  If independently accepted, the compact formal argument resolves the RH/GRH zero-location statements by linking prime-error bounds to heights of automorphic families. It does **not** solve every prime-number mystery, provide fast factorization, or make the primes nonrandom.

My work reviewed and repackaged the exposition. It did **not** independently certify the complete compact Lean proof.

# 2. The claims checked

| Claim in the summary | Check | Source |
|---|---|---|
| "unsolved for 167 years" | Correct: Riemann's paper is from 1859, and 2026 - 1859 = 167 (computed). | [Clay Mathematics Institute](https://www.claymath.org/millennium/riemann-hypothesis/) |
| RH: nontrivial zeros on Re(s) = 1/2 | Correct. The formal statement is Mathlib's `RiemannHypothesis`. | [Mathlib docs](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/RiemannZeta.html#RiemannHypothesis) |
| "GRH" | Here GRH means Dirichlet L-functions only (all moduli, all characters), not Dedekind, Hecke or automorphic L-functions. | [Sutherland](https://math.mit.edu/~drew/grh/) |
| Steps 3 to 5 (cancellation, analytic translation, functional equation) | Match the Lean: `star_inequality` (the shared main height cancels), `New.grh` (Landau criterion with a quadratic-twist input and a window), `New.zeros_on_line` (reflection). | [`New/Main.lean:121-204`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121-L204); [docs/12](12-verification.md) section 2.2 |
| "an independent compact-toolchain replay ... remain[s]" | **Out of date as written.** Independent parties have already replayed the compact edition at commit `72fead1`. Kimi has since replayed it too, on 17 December 2026 ([docs/17](17-certification.md)). | [Sutherland, short proof](https://math.mit.edu/~drew/shortgrh/); [Molnár, arXiv:2611.39024](https://arxiv.org/abs/2611.39024) |
| "If independently accepted" | The formal proof is independently machine-checked. What is not yet done is mathematicians reading and refereeing it. | [docs/12](12-verification.md) section 1.3 |
| 21 CHECKED, two textbook comparisons pending, Rubinstein v2 not exact matches | Correct per Kimi's phase 7 records: 0 of 13 closed, 5 partial, 8 open. | [`GAPS.md`](../kimi-deliver/phase7/reports/GAPS.md); [`RUBINSTEIN-V2-13.md`](../kimi-deliver/phase7/reports/RUBINSTEIN-V2-13.md) |
| "Why was it so difficult", "the key conceptual move" | Interpretation, not checkable fact. It is consistent with the source comments (for example "`h_main` cancels" in `star_inequality`). | [`New/Main.lean:121`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121) |

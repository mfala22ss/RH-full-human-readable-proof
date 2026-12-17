# After the proof: what is still not understood, what it gives for primes, and Kimi's open items

Research note, 17 December 2026, by Claude Code. Every source was retrieved this session unless it is
marked [UNVERIFIED]. Status words follow the repository's convention: ESTABLISHED (read in a primary
source), ANALYSIS (Claude Code's own reasoning), [UNVERIFIED] (not checked this session).

## The short answer

The Lean proof settles one statement: every nontrivial zero of $\zeta$, and of every Dirichlet
$L$-function, has real part $1/2$. A great deal is still open:

- **why** the statement is true, in a form a mathematician can follow;
- the same statement for the wider families of $L$-functions (an OpenAI preprint of 11 December 2026 claims the Dedekind, finite-order Hecke and Artin cases; see section 1.2);
- the finer behaviour of the zeros (simplicity, spacing, independence);
- most famous questions about primes (twin primes, Cramér's gap conjecture).

For primes, the proof turns a long list of conditional theorems into theorems. These include the
sharpest known error term in the prime number theorem, gaps between primes of size at most
$0.88\sqrt p\log p$, a deterministic Miller primality test, and polynomial bounds for the least prime in
an arithmetic progression. It does not give a formula for primes, and it does not give a fast
deterministic way to *find* a large prime.

Kimi's "not yet proven" items are not gaps in the proof. They are places where Kimi's written account
quotes a result instead of proving it in prose. Every one of them is proved in the Lean, which the
kernel checked in full ([docs/17](17-certification.md)).

| Part | Question | Section |
|---|---|---|
| A | What is still not understood about RH, now that the statement is proved | 1 |
| B | What the proof gives for primes, and what it does not | 2 |
| C | Kimi's "not proven" items: what they are and where each sits in the literature | 3 |

## 1. What is still not understood

### 1.1 The proof itself is not yet understood by people

ESTABLISHED. The proof exists as Lean code. The compact edition is about 76,000 lines. The original
release was about 17.4 million lines, with the informal draft reported at over 250,000 pages
([Rubinstein's project page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/);
[docs/15](15-related-work.md)). Sutherland's verification page states that the checks "say nothing about
whether the argument has been read or understood by a mathematician"
([Sutherland](https://math.mit.edu/~drew/shortgrh/), updated 27 Nov 2026). The Clay Mathematics
Institute called the announcement historic. It has not decided on the prize, and it says formal
verification alone is not enough
([The Decoder](https://the-decoder.com/clay-mathematics-institute-calls-the-riemann-proof-a-moment-of-enormous-historic-significance-but-wont-pay-until-humans-understand-it/);
[WinBuzzer, 2 Dec 2026](https://winbuzzer.com/2026/12/02/ai-assisted-proof-of-riemann-hypothesis-leaves-1-million-prize-undecided-xcxwbn/)).
The Clay rule requiring publication followed by two years of acceptance is [UNVERIFIED] this session.

None of the readable accounts has been refereed. Two claim to be complete:

- Liu's 698-page written proof ([arXiv:2611.38136](https://arxiv.org/abs/2611.38136)). It is an
  independent re-derivation that cites deep published theorems.
- Zhou, Terzopoulos and Wu ([arXiv:2612.13303](https://arxiv.org/abs/2612.13303)). It writes out every
  argument of `src/New` at our commit as 113 units, and cites `src/Lib`.

The others are incomplete:

- Banks's expository preprint ([arXiv:2612.09198](https://arxiv.org/abs/2612.09198)) outlines
  Theorems A, B and C.
- Rubinstein's guides. His 265-page zeta paper reduces the main inequality to numbered hypotheses rather
  than proving them ([zeta paper v2](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)).
- This repository's readable form: 24 steps EXPLAINED and 21 CHECKED, all graded by Kimi itself. It
  translates the top of each branch of the Lean tree and leaves 59 items open.

Corrected 17 December 2026: this paragraph first said every readable account was incomplete. The
comparison in [docs/21](21-written-proofs-compared.md) found the two complete ones.

So the most basic open question is the explanation itself: why the method works.

The method is also unlike what most people expected. Alpöge's note describes chains of theta lifts, of
length about $\sqrt X$, that imitate multiplicity in the function-field proof. Its first step descends
from Stepanov's method for curves over finite fields
([IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof)). ANALYSIS: the proof is algebraic and
automorphic. It supplies no Hilbert-Pólya operator (a self-adjoint operator whose eigenvalues are the
zeros) and no spectral reason for the zeros' statistics. Those questions stay open.

Doubts raised against the formal proof have been answered rather than left standing. Nielsen argued that
some predicates on the proof route are trivially true. The independent build and dependency audit
[arXiv:2611.37492](https://arxiv.org/abs/2611.37492) responds that this does not invalidate the
kernel-checked theorem ([docs/01](01-why-the-lean-proof-is-not-readable.md)).

### 1.2 Other $L$-functions

ESTABLISHED. The Alpöge-Claude proof covers $\zeta$ and Dirichlet $L$-functions only
([docs/12](12-verification.md)). A Dedekind zeta function of an abelian field is a product of Dirichlet
$L$-functions (for a quadratic field, $\zeta_K(s)=\zeta(s)L(s,\chi_D)$), so its Riemann hypothesis
follows from that proof.

**Correction, found 17 December 2026 after the first version of this note.** On 11 December 2026 OpenAI
released a preprint claiming the Riemann hypothesis for the Dedekind zeta function of *every* number
field, with corollaries for finite-order Hecke and Artin $L$-functions
([OpenAI, The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026)).
ESTABLISHED by reading Prove2Me's records this session: the Lean statements of the main theorem
([`OAI.NumberTheory.ERH.extended_riemann_hypothesis`](https://prove2.me/theorems/5e799c0e-cb20-5a73-bd25-1e80135bfb84)) and of
both corollaries ([Hecke](https://prove2.me/theorems/333940b4-ff31-582b-969f-774076bc0cd8),
[Artin](https://prove2.me/theorems/8099aa91-3af9-5a90-85c0-2e323045f01f)) are marked **Proved**. Claude Code did not rebuild
that proof. The paper has not been refereed, and the Prove2Me mission's own text says so.

So, if that claim holds, the boundary moves. What would still be open:

- Hecke $L$-functions of characters of infinite order (Prove2Me's mission
  [`MusicOfPrimes.hecke_grh`](https://prove2.me/theorems/73e25778-eb2d-4f91-bc7a-7938f23bcb24), for unitary Hecke characters,
  is still Open);
- $L$-functions of elliptic curves and modular forms;
- automorphic $L$-functions of degree two and more (the "grand" Riemann hypothesis);
- Artin's holomorphy conjecture itself, which is a different statement from the Riemann hypothesis for
  Artin $L$-functions (Prove2Me: [Artin holomorphy](https://prove2.me/theorems/c0656ae0-807b-54fa-a465-503c67a4b134), Open).

### 1.3 The finer structure of the zeros

RH places the zeros on a line. It says nothing about how they sit on that line. Still open:

| Question | Status | Source |
|---|---|---|
| Are all zeros simple? | Open. Under RH Montgomery proved that at least $2/3$ are simple, so that bound now holds. Alpöge and Furman report more than $2/3$ simple and on the line unconditionally. | [Goldston et al., arXiv:2507.06823](https://arxiv.org/abs/2507.06823); [Alpöge-Furman, arXiv:2608.13637](https://arxiv.org/abs/2608.13637) |
| Pair correlation (Montgomery) and GUE statistics | Open conjectures; numerically supported by Odlyzko | [Connes](https://alainconnes.org/wp-content/uploads/JOMP_V02N01P01-2.pdf); [arXiv:2211.11671](https://arxiv.org/abs/2211.11671) |
| Linear independence of the zeros' ordinates over $\mathbb Q$ (LI) | Open. Prime-race results (Rubinstein-Sarnak) assume GRH and LI, so only LI is now missing for Dirichlet characters. Rubinstein-Sarnak attribution [UNVERIFIED] this session. | [Zenodo survey, unrefereed](https://zenodo.org/records/24660098) |
| Lindelöf hypothesis, $\zeta(1/2+it)\ll_\varepsilon t^\varepsilon$ | RH implies it, so it is now proved | [arXiv:2211.11671](https://arxiv.org/abs/2211.11671) |
| De Bruijn-Newman constant $\Lambda$ | RH is equivalent to $\Lambda\le0$, and Rodgers and Tao proved $\Lambda\ge0$, so $\Lambda=0$ | [Rodgers-Tao, Forum Math. Pi 8 (2020) e6](https://doi.org/10.1017/fmp.2020.6) |

### 1.4 The great questions about primes are not touched

ANALYSIS. RH controls how far $\pi(x)$ strays from $\operatorname{li}(x)$ on average over large ranges.
It does not decide any of these:

- twin primes;
- Goldbach's conjecture;
- Cramér's conjecture that gaps are $O((\log p)^2)$; RH gives only about $\sqrt p\log p$;
- whether every interval $[n^2,(n+1)^2]$ contains a prime (Legendre). Under RH the best recent
  result is for $[x^\alpha,(x+1)^\alpha]$ with $\alpha\ge2.2158$
  ([Varadarajan, arXiv:2612.04283](https://arxiv.org/abs/2612.04283), preprint, 2 Dec 2026).

### 1.5 Which of these already have a Lean statement

ESTABLISHED by reading Prove2Me's mission records through its API and the
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures) repository (Google DeepMind,
commit `b8206805`, 17 December 2026) this session. Prove2Me's "Proved" means a Lean proof of that exact
statement was accepted by its checker. Claude Code rebuilt none of them.

| Question | Prove2Me | formal-conjectures |
|---|---|---|
| RH for $\zeta$ | Proved ([Mathlib form](https://prove2.me/theorems/f1eccbd4-3af0-46da-b120-55b13cc8d8db)); a duplicate mission statement [`riemann_hypothesis`](https://prove2.me/theorems/126a7fca-f65c-4a98-8783-2f7061db0298) still shows Open | [`riemannHypothesis`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Millennium/RiemannHypothesis.lean), solved, linking the Lean proof |
| GRH for Dirichlet $L$-functions | Proved ([OAI form](https://prove2.me/theorems/e376f509-c7ae-58c8-b9b5-88aa9e03b53d)) | `generalized_riemann_hypothesis`, solved |
| RH for all Dedekind zeta functions | Proved ([OAI form](https://prove2.me/theorems/5e799c0e-cb20-5a73-bd25-1e80135bfb84); [mission form](https://prove2.me/theorems/595e7cad-f513-5baf-bada-3e5398110bd3)) | `extended_riemann_hypothesis`, still tagged **open** |
| RH for Hecke $L$-functions | Finite order: Proved ([OAI](https://prove2.me/theorems/333940b4-ff31-582b-969f-774076bc0cd8)). Unitary: [Open](https://prove2.me/theorems/73e25778-eb2d-4f91-bc7a-7938f23bcb24) | none found by file name |
| Simplicity of zeros | Only numerical cases: low zeros mod 13 and 17 ([Open](https://prove2.me/theorems/1bbebe55-a926-4cf2-80f6-e100053a4033)) | [`RiemannZetaZeros.lean`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Paper/RiemannZetaZeros.lean): at least $2/3$ simple, solved, with a Lean proof linked; 100% simple, open |
| Montgomery pair correlation | Only a partial version: [QED-E105](https://prove2.me/theorems/9edfbcd8-f90e-4db4-b99f-fbce19b55ed7), Open | [`montgomery_pair_correlation_conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean), open, stated with RH as a hypothesis |
| Linear independence of zeros (LI) | none found | none found by file name |
| Lindelöf hypothesis | [Proved](https://prove2.me/theorems/1d89e3d2-b52d-401b-9df4-fd79c039b35f) | none found by file name |
| Hilbert-Pólya | [Proved](https://prove2.me/theorems/ba6a9aef-abe0-4fe6-88db-a2f92c788d63), see the caveat below | none found by file name |
| Twin primes | [Open](https://prove2.me/theorems/a3b92c39-d1c4-4e69-9aca-81bf1d0ce94f); bounded gaps [$H_1\le246$](https://prove2.me/theorems/1bcc1874-b732-5605-9a5c-880ec557a94a), Open | [`twin_primes`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/TwinPrimes.lean), open |
| Goldbach | [Open](https://prove2.me/theorems/2d470459-e616-47e2-a491-343c6d3aaafd); weak Goldbach [Open](https://prove2.me/theorems/bd7591ca-487c-46f4-83ff-9374082d13b0) | [`goldbach`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/GoldbachConjecture.lean), open; ternary Goldbach, solved |
| Cramér | none found | [`cramer_conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/CramerConjecture.lean), open; the RH-conditional $O(\sqrt{p}\log p)$ bound, solved |
| Legendre | none found; Brocard [Open](https://prove2.me/theorems/d18dc170-ed22-41d9-934b-d199f8ebaa03) | [`legendre_conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/LegendreConjecture.lean), open |
| Hardy-Littlewood prime $k$-tuples | [Open](https://prove2.me/theorems/207bff75-ab7c-4d48-b7da-b72e45ce4724) | not checked |
| Artin primitive roots | none found | [`artin_primitive_roots`](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/ArtinPrimitiveRootsConjecture.lean), open; the version assuming Hooley's hypothesis, solved |

"None found" means none of the keyword searches matched. It does not mean no such statement exists.

ANALYSIS, two cautions:

- **The Hilbert-Pólya entry is weaker than its name.** The Lean statement asks only for some
  self-adjoint operator whose eigenvalues are the ordinates of the zeros. Once RH is known, the operator
  that multiplies the $n$th coordinate of a sequence by the $n$th ordinate does that. So "Proved" here
  adds nothing beyond RH. It is not the spectral explanation the conjecture is really after.
- **Mathlib's `NumberField.dedekindZeta` is only the series.** For $\Re s\le1$ it returns the value $0$,
  so a careless statement of the extended Riemann hypothesis would be vacuous. Both formal-conjectures and
  the Prove2Me mission avoid this by quantifying over every analytic continuation (`IsDedekindZeta`).
  Any new statement should be checked the same way.

## 2. What the proof gives for primes

### 2.1 Theorems that were conditional on RH or on GRH for Dirichlet $L$-functions

Each row was stated with RH, or with GRH for Dirichlet $L$-functions, as a hypothesis. That hypothesis is
now a Lean theorem. A careful author may still write "if the Alpöge-Claude statements are accepted"
([arXiv:2609.16048](https://arxiv.org/abs/2609.16048)); MathWorld already calls such results
unconditional ([MathWorld](https://mathworld.wolfram.com/RiemannZetaFunctionZeros.html)).

| Result | Statement | Source |
|---|---|---|
| Error in the prime number theorem | $\lvert\pi(x)-\operatorname{li}(x)\rvert<\dfrac{\sqrt x\,\log x}{8\pi}$ for $x\ge2657$, and $\lvert\psi(x)-x\rvert<\dfrac{\sqrt x\,\log^2x}{8\pi}$ for $x\ge73.2$ | [Schoenfeld, Math. Comp. 30 (1976) 337-360](https://www.ams.org/journals/mcom/1976-30-134/S0025-5718-1976-0457374-X/S0025-5718-1976-0457374-X.pdf). The $\psi$ bound is already a Lean theorem, `schoenfeld_strict_bound` ([Sutherland](https://math.mit.edu/~drew/shortgrh/)) |
| Gaps between consecutive primes | For $x\ge4$ there is a prime in $[x,\,x+\tfrac{22}{25}\sqrt x\log x]$, so $p_{n+1}-p_n\le\tfrac{22}{25}\sqrt{p_n}\log p_n$ for $p_n>3$ | [Carneiro-Milinovich-Soundararajan, arXiv:1708.04122](https://arxiv.org/abs/1708.04122), Theorem 5 |
| Large values of the divisor sum | $\sigma(n)<e^\gamma n\log\log n$ for all $n>5040$ (equivalent to RH) | [Robin, J. Math. Pures Appl. 63 (1984)](https://arxiv.org/abs/1211.6944) |
| Deterministic Miller primality test | Every odd composite $n$ has a Miller witness at most $2(\log n)^2$, so testing those bases decides primality | [Bach, Math. Comp. 55 (1990) 355-380](https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8/S0025-5718-1990-1023756-8.pdf) |
| Least quadratic non-residue | Every proper subgroup of $(\mathbb Z/q\mathbb Z)^\times$ misses a number at most $2(\log q)^2$ (Ankeny, made explicit by Bach) | [Bach (1990)](https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8/S0025-5718-1990-1023756-8.pdf); [Lamzouri-Li-Soundararajan](https://www.math.ksu.edu/~xiannan/papers/QuaResL1ver2Sound.pdf) |
| Least prime in an arithmetic progression | For $q>3$ and $(a,q)=1$ the least prime $p\equiv a\pmod q$ is at most $(\varphi(q)\log q)^2$ | [Lamzouri-Li-Soundararajan, Math. Comp. 84 (2015)](https://www.math.ksu.edu/~xiannan/papers/QuaResL1ver2Sound.pdf); earlier [Bach-Sorenson (1996)](https://www.ams.org/journals/mcom/1996-65-216/S0025-5718-96-00763-6/) |

ANALYSIS: the non-residue bound has a direct algorithmic use. Taking square roots modulo a prime with
Tonelli-Shanks needs one quadratic non-residue, and the bound means a deterministic search finds one
quickly. The same holds for the other algorithms in number theory that need a non-residue.

### 2.2 Results that need more than the Dirichlet case

These rely on RH for Dedekind zeta functions of non-abelian fields, or for Hecke or automorphic
$L$-functions. They were conditional before. ANALYSIS: if the OpenAI preprint of section 1.2 is right,
the first two become unconditional too, because they need RH only for Dedekind zeta functions; the third
needs Hecke $L$-functions of finite order, which that preprint's corollary also claims. None of this has
been refereed.

- **Artin's primitive-root conjecture.** Hooley's proof needs RH for the Dedekind zeta functions of the
  Kummer fields $\mathbb Q(\zeta_k,a^{1/k})$, which are not abelian
  ([Hooley, J. Reine Angew. Math. 225 (1967)](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/artin.pdf);
  [MathWorld](https://mathworld.wolfram.com/ArtinsConjecture.html)). The Lean statement, with Hooley's
  hypothesis as an explicit assumption, is in
  [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/b82068059201485513dab40429d151705e3ba299/FormalConjectures/Wikipedia/ArtinPrimitiveRootsConjecture.lean).
- **The effective Chebotarev theorem** of Lagarias and Odlyzko for general extensions
  ([Pierce-Turnage-Butterbaugh-Wood, arXiv:1709.09637](https://arxiv.org/abs/1709.09637)).
- **Bach's bounds for class-group generators.** ANALYSIS: these use $L$-functions of class-group
  characters, which are Hecke $L$-functions of finite order, not Dirichlet ones.

An unrefereed survey sorts the conditional literature this way too
([Zenodo 24660098](https://zenodo.org/records/24660098)).

### 2.3 Can we now find primes?

Partly. There are three different questions here.

1. **A formula for the $n$th prime.** No. RH gives no such formula. It bounds how far the count of primes
   is from $\operatorname{li}(x)$.
2. **Certifying that a number is prime.** Yes, and faster deterministically. Unconditionally, the best
   deterministic test is the Lenstra-Pomerance version of AKS, in time
   $\tilde O((\log n)^6)$ ([J. Eur. Math. Soc. 21 (2019)](https://ems.press/journals/jems/articles/16019)).
   With Bach's bound, the Miller test checks $2(\log n)^2$ bases. ANALYSIS: each base costs one modular
   exponentiation, about $\tilde O((\log n)^2)$ with fast multiplication, so the total is about
   $\tilde O((\log n)^4)$. A December 2026 preprint gives a deterministic test in $\tilde O(L^3)$ bit
   operations for an $L$-bit number, assuming only GRH for Dirichlet $L$-functions
   ([Qin-Sun, arXiv:2612.17054](https://arxiv.org/abs/2612.17054), unrefereed). A Lean development
   (ESTABLISHED, read in its README this session) already checks the Miller test correct from the Alpöge-Claude GRH statement and one classical constant,
   both as named hypotheses ([anthem87/arcs-miller](https://github.com/anthem87/arcs-miller)).
3. **Finding a new large prime deterministically.** Still slow. The best known deterministic method takes
   time about $N^{1/2+o(1)}$ to find a prime near $N$ ([Tao-Croot-Helfgott, Math. Comp. 81 (2012)
   1233-1246](https://arxiv.org/abs/1009.3956)). ANALYSIS: RH guarantees a prime within
   $0.88\sqrt N\log N$ of $N$, but searching a window that long by testing each number is also about
   $N^{1/2}$. Doing better needs a new idea, not RH. In practice, primes are found by picking random
   numbers and testing them, which takes time polynomial in $\log N$ with high probability. That was
   already true before the proof.

ANALYSIS, for cryptography: RSA and elliptic-curve security rest on factoring and discrete logarithms,
not on RH. The proof changes guarantees, not attacks. Key generation can now use a deterministic,
proved-correct primality check in place of a probabilistic one.

## 3. Kimi's "not proven" items

### 3.1 What the lists are

ESTABLISHED by count from the files in this repository. Kimi lists three kinds of item:

| List | Size | Where |
|---|---|---|
| Open dependencies in the 12 section reviews | 59 | `section-NN.pdf` in [`kimi-deliver/section-audits/`](../kimi-deliver/section-audits/README.md) |
| Named deep inputs not re-proved in prose, including 2 pending textbook comparisons | about 25 | [`DEEP-INPUTS.md`](../kimi-deliver/phase7/reports/DEEP-INPUTS.md) |
| Rubinstein's v2 hypotheses H0 to H12, compared with the compact proof | 13: 5 partial, 8 open | [`RUBINSTEIN-V2-13.md`](../kimi-deliver/phase7/reports/RUBINSTEIN-V2-13.md) |

None of these is a mathematical gap. Kimi's own file says each deep input is an "existing Lean
declaration", and that the v2 verdicts are "not about the truth of any hypothesis and not a kernel
verdict". Each item marks a place where the written proof is not yet self-contained.

### 3.2 The items, grouped, with their place in the literature

| Group | Examples | Where it stands |
|---|---|---|
| Independent replay (11 of the 59; 5 are only this) | 1: 5.3; 2: 5.3; 3: 6.1; 4: 6.6; 12: 3.7 | **Closed.** Kimi's full Lean 4.35.0 build on 17 December 2026 ([docs/17](17-certification.md)). The other 6 combine replay with another item, and only the replay part is closed. |
| Prime-window input: textbook comparison | 1: 5.1; 5: 6.1, 6.2; `exists_prime_modEq_one_log_mem` | Montgomery-Vaughan Corollary 11.19 is the Siegel-Walfisz theorem (p. 381): $\psi(x;q,a)=x/\varphi(q)+O(xe^{-c\sqrt{\log x}})$ uniformly for $q\le(\log x)^A$ ([arXiv:2612.25932](https://arxiv.org/abs/2612.25932); [arXiv:1504.04904](https://arxiv.org/abs/1504.04904)). ANALYSIS: Kimi's input asks for a prime $p\equiv1\pmod{M^k}$ with $\log p\in[U,U+W]$, $U\ge W$ and $M^k\le W^A$. So the modulus is at most $(\log p)^A$, which is the Siegel-Walfisz range, and the window is wide, so the comparison should go through. Someone with the book still has to check the constants and close it. |
| Landau's theorem: textbook comparison | 1: 5.2; 4: 6.4; 7: 2.5; `IsPolar.landau` | Montgomery-Vaughan Lemma 15.1: if $G$ is eventually of one sign, $\int_1^\infty G(u)u^{-s}\,du$ is analytic for $\Re s>\sigma_c$ but not at $s=\sigma_c$ ([statement quoted in arXiv:2101.01265](https://arxiv.org/abs/2101.01265)). ANALYSIS: this has the same shape as Kimi's "polar positive-measure Landau mechanism" (eventual one-sided error, so no pole to the right). The exact normalization still needs checking against the book. |
| Classical analytic number theory | 4: 6.1, 6.3, 6.5; 7: 2.6, 3.3, 4.3, 4.5, 5.3; 11: 3.5; 12: 1.8, 2.6 | Textbook material: functional equations, Gauss sums, Pólya-Vinogradov, reduction to primitive characters, Laplace and Taylor expansions of the prime-error integral. ANALYSIS: routine for an exposition. Davenport's *Multiplicative Number Theory* and Montgomery-Vaughan cover them [UNVERIFIED for exact theorem numbers]. |
| Quadratic twist that avoids zeros | 4: 6.2; `exists_entireL_quadTwist_ne_zero` | Zero-density estimates for families of quadratic $L$-functions. The standard tool is Heath-Brown's large sieve for real characters ([Acta Arith. 72 (1995) 235-275](https://eudml.org/doc/206794)). Kimi compared Jutila's Theorem 2 and found different normalizations. ANALYSIS: probably the hardest of the analytic inputs to write up, and the place where a referee should look. |
| Geometry of numbers, lattices, volumes and heights | 2: 5.1, 5.2; 5: 4.2, 6.3, 6.4; 6: all six; 8: 1.4, 3.3; 9: 5.3; 10: 4.2; 11: 1.3, 2.4 | Specific to this proof: short bases, transference, covolume factorization, Gram determinants, product-formula heights. Background: Minkowski's theorems and Arakelov slopes. Kimi could not obtain Bost-Gaudron at hypothesis level. ANALYSIS: this is the core of the argument, and most of it has no textbook counterpart. It has to be written out from the Lean. |
| Automorphic and Galois inputs | 8: 1.5, 2.5, 4.4; 9: 1.4, 2.3, 3.4, 4.5, 6.3, 7.6; 10: 1.5, 2.5 | Anticyclotomic twists, Selmer-length and odd-class bounds, theta-lift periods, Galois depth operators. Background: the Rallis inner product formula for theta lifts ([Gan-Qiu-Takeda, Invent. Math. 198 (2014) 739-831](https://link.springer.com/article/10.1007/s00222-014-0509-0)); Stepanov's method for the root count. ANALYSIS: the deepest part, and the part a human referee most needs to read. |
| Comparison with the original route | 3: 2.1, 4.2, 5.1; Rubinstein H0 to H12 | These compare the compact proof with Rubinstein's reconstruction of Alpöge's *original* lattice route. The compact proof replaces slope estimates with Gram determinants, so 8 of 13 hypotheses have no term-by-term match. ANALYSIS: this is a difference of route, not a missing proof, and it can stay open without affecting the result. |

### 3.3 What would close them

ANALYSIS, in order of cost:

1. **Already closed:** the replay items.
2. **Cheap:** obtain Montgomery-Vaughan (chapter 11 and section 15.1), compare the two statements line by
   line, and close the two pending comparisons and the 6 items that rest on them.
3. **Moderate:** write the classical analytic inputs out in standard form, citing Davenport and
   Montgomery-Vaughan.
4. **Expensive:** write the lattice, height, automorphic and Galois inputs out as mathematics, from the
   Lean. This is the bulk of the work that turns a machine-checked proof into a human-readable one. It is
   also where a human referee is indispensable.

### 3.4 How to close each open dependency and put it into the papers

ANALYSIS. The 59 items sort into five classes. The class was assigned from each item's title in the
section reviews, not from re-reading every proof, so a few may move once the work starts. The full list
is in Appendix A and in [`18-open-dependencies.csv`](18-open-dependencies.csv).

| Class | Count | What closes it | Where it goes in the paper |
|---|---|---|---|
| R: replay only | 5 | Nothing more: Kimi's full build ([docs/17](17-certification.md)) | One sentence in the verification section citing the certification archive |
| T: textbook comparison | 6 | Read Montgomery-Vaughan Corollary 11.19 and Lemma 15.1; write the book statement, the Lean statement and the change of variables between them | A numbered lemma with an exact citation and a short "normalization" paragraph |
| C: classical input | 13, plus 1 also needing replay | Write the standard argument (functional equation, Gauss sums, Pólya-Vinogradov, primitive reduction, quadratic-twist density) with a textbook citation | Appendix A of the paper, "Classical analytic inputs" |
| L: proof-specific | 27, plus 5 also needing replay | Read the Lean declaration and write its proof as mathematics: statement, hypotheses, each step | The main text, as lemmas with proofs; long ones in Appendix B |
| V: route comparison | 2 | Nothing for the proof; optional remark | A remark in the comparison with Rubinstein's v2 |

The rule for every item is the same. Each open dependency becomes a numbered lemma in the paper. It has
a full statement, then either a written proof or an exact citation (book, theorem number, page) with a
check that the normalizations agree. It ends with the name of the Lean declaration that proves it, in a
footnote, so a reader can check the prose against the machine. An item counts as closed when that lemma
is written and a second reader (Kimi on a fresh pass, then a human) has checked it. Moving it to the
EXPLAINED column alone does not close it.

The order should follow cost: R items now, then the 6 T items (one book), then the 14 C items, then the
32 L items section by section from 2 to 11. Kimi's phase 8 prompt handles fonts, abstract and vocabulary;
closing the dependencies is a separate phase 9 that rewrites the content.

## Appendix A. The 59 open dependencies, classified

Classes as in section 3.4. Section numbers refer to `kimi-deliver/section-audits/section-NN.pdf`.

| Sec. | Item | Title | Class | Status |
|---|---|---|---|---|
| 01 | 5.1 | Primary comparison for the prime-window input | T | Open: compare with book |
| 01 | 5.2 | Primary comparison for the form of Landau’s theorem | T | Open: compare with book |
| 01 | 5.3 | Independent replay | R | Closed (docs/17) |
| 02 | 5.1 | Full local valuation argument for the model case | L | Open: write proof from Lean |
| 02 | 5.2 | Complete source proof of the covolume application | L | Open: write proof from Lean |
| 02 | 5.3 | Independent replay | R | Closed (docs/17) |
| 03 | 2.1 | Ordinary analytic proof versus the cited outline | C | Open: write in standard form |
| 03 | 4.2 | Exact correspondence with v2 | V | Optional: route difference |
| 03 | 5.1 | Original manuscript hypotheses and alternative budget branches | V | Optional: route difference |
| 03 | 6.1 | Independent source replay | R | Closed (docs/17) |
| 04 | 6.1 | Underlying analytic number theory for the series | C | Open: write in standard form |
| 04 | 6.2 | Full quadratic-twist density argument | C | Open: write in standard form |
| 04 | 6.3 | Moment differentiation and Taylor analysis | C | Open: write in standard form |
| 04 | 6.4 | Primary textbook comparison for Landau’s theorem | T | Open: compare with book |
| 04 | 6.5 | Functional-equation normalization | C | Open: write in standard form |
| 04 | 6.6 | Independent compact replay | R | Closed (docs/17) |
| 05 | 4.2 | Norm of the principal product | L | Open: write proof from Lean |
| 05 | 6.1 | The analytic proof of the prime-window theorem | T | Open: compare with book |
| 05 | 6.2 | Primary textbook attribution for the prime windows | T | Open: compare with book |
| 05 | 6.3 | The elementary sphere and factorization inputs | L | Open: write proof from Lean |
| 05 | 6.4 | Filling and row-space nonvanishing | L | Open: write proof from Lean |
| 05 | 6.5 | Independent replay and library verification | R+L | Replay closed; proof from Lean open |
| 06 | 2.3 | The final scale and place-count comparison | L | Open: write proof from Lean |
| 06 | 3.5 | Short spanning and archimedean norm inputs | L | Open: write proof from Lean |
| 06 | 3.6 | Local divisibility and the index comparison | L | Open: write proof from Lean |
| 06 | 4.5 | The analytic spread and filling construction | L | Open: write proof from Lean |
| 06 | 5.4 | Packet, correlation and analytic main-term inputs | L | Open: write proof from Lean |
| 06 | 6.4 | Complete scale-bound derivation and global replay | R+L | Replay closed; proof from Lean open |
| 07 | 2.5 | Primary comparison with Lemma 15.1 | T | Open: compare with book |
| 07 | 2.6 | General analytic theorem library | C | Open: write in standard form |
| 07 | 3.3 | The prime-error polar construction | C | Open: write in standard form |
| 07 | 4.3 | Gaussian theta and interpolation inputs | C | Open: write in standard form |
| 07 | 4.5 | Pólya-Vinogradov and the summable reductions | C | Open: write in standard form |
| 07 | 5.3 | Primitive reduction, primitive twists, reciprocity and progressions | C | Open: write in standard form |
| 07 | 5.4 | Independent replay and documentary coverage | R+C | Replay closed; classical write-up open |
| 08 | 1.4 | Fitting ideals and the determinant construction | L | Open: write proof from Lean |
| 08 | 1.5 | Character ties and channel-length inputs | L | Open: write proof from Lean |
| 08 | 2.5 | Packet, local correlation and passage to a positive-type estimate | L | Open: write proof from Lean |
| 08 | 3.3 | Equal-rank, top-exchange and plane-descent analysis | L | Open: write proof from Lean |
| 08 | 4.4 | Sequential limits, rapidity and simultaneous equivariance | L | Open: write proof from Lean |
| 08 | 4.5 | Independent replay and the other components | R+L | Replay closed; proof from Lean open |
| 09 | 1.4 | The anticyclotomic selection and balanced rows | L | Open: write proof from Lean |
| 09 | 2.3 | Construction of cuts and the cut-window walk | L | Open: write proof from Lean |
| 09 | 3.4 | The substitution, residue-field and minimality inputs | L | Open: write proof from Lean |
| 09 | 4.5 | Comparison forms, tested projection and the preceding Hecke height | L | Open: write proof from Lean |
| 09 | 5.3 | Grid periods, dual pairings and height normalization | L | Open: write proof from Lean |
| 09 | 6.3 | The safe-pairing walk and depth operators | L | Open: write proof from Lean |
| 09 | 7.6 | Rows, odd classes and the final denominator arguments | L | Open: write proof from Lean |
| 09 | 7.7 | Independent replay and the two scale comparisons | R+L | Replay closed; proof from Lean open |
| 10 | 1.5 | Triangle and Hecke-pairing inputs | L | Open: write proof from Lean |
| 10 | 2.5 | Comparison forms and fit-family construction | L | Open: write proof from Lean |
| 10 | 4.2 | Common family and scalable coarse axioms | L | Open: write proof from Lean |
| 11 | 1.3 | Higher-level family data | L | Open: write proof from Lean |
| 11 | 2.4 | The final scale-magnitude comparison | L | Open: write proof from Lean |
| 11 | 3.5 | Polar moments and the record change | C | Open: write in standard form |
| 11 | 3.7 | Scale normalization and compact replay | R+L | Replay closed; proof from Lean open |
| 12 | 1.8 | Analytic inputs to the half-plane conclusion | C | Open: write in standard form |
| 12 | 2.6 | Primitive representatives and reflection | C | Open: write in standard form |
| 12 | 3.7 | Compact replay and exported axiom reports | R | Closed (docs/17) |

## References

All retrieved 17 December 2026 unless marked.

- E. Bach, Explicit bounds for primality testing and related problems, *Math. Comp.* 55 (1990), 355-380.
- E. Bach, J. Sorenson, Explicit bounds for primes in residue classes, *Math. Comp.* 65 (1996), 1717-1735.
- W. D. Banks, The Alpöge-Claude proof of the Riemann hypothesis, arXiv:2612.09198 (2026), preprint.
- E. Carneiro, M. B. Milinovich, K. Soundararajan, Fourier optimization and prime gaps, arXiv:1708.04122.
- W. T. Gan, Y. Qiu, S. Takeda, The regularized Siegel-Weil formula and the Rallis inner product formula,
  *Invent. Math.* 198 (2014), 739-831.
- D. R. Heath-Brown, A mean value estimate for real character sums, *Acta Arith.* 72 (1995), 235-275.
- C. Hooley, On Artin's conjecture, *J. Reine Angew. Math.* 225 (1967), 209-220.
- Y. Lamzouri, X. Li, K. Soundararajan, Conditional bounds for the least quadratic non-residue and related
  problems, *Math. Comp.* 84 (2015), 2391-2412.
- H. W. Lenstra Jr., C. Pomerance, Primality testing with Gaussian periods, *J. Eur. Math. Soc.* 21 (2019),
  1229-1269.
- H. L. Montgomery, R. C. Vaughan, *Multiplicative Number Theory I*, Cambridge (2007): Corollary 11.19
  and Lemma 15.1, identified through secondary sources; the book itself was not read.
- C. Qin, X. Sun, Deterministic primality testing in nearly cubic time under GRH, arXiv:2612.17054 (2026),
  preprint.
- G. Robin, Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann,
  *J. Math. Pures Appl.* 63 (1984), 187-213.
- B. Rodgers, T. Tao, The De Bruijn-Newman constant is non-negative, *Forum Math. Pi* 8 (2020), e6.
- OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, OpenAI Math Release preprint,
  11 December 2026, not refereed.
- M. O. Rubinstein, guides and zeta paper v2, University of Waterloo (2026).
- L. Schoenfeld, Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II, *Math. Comp.* 30 (1976),
  337-360.
- A. Sutherland, Shorter Lean proof of RH and GRH for Dirichlet L-functions: verification files, updated
  27 Nov 2026.
- T. Tao, E. Croot, H. Helfgott, Deterministic methods to find primes, *Math. Comp.* 81 (2012), 1233-1246.
- B. Varadarajan, Primes between consecutive real powers under the Riemann hypothesis, arXiv:2612.04283
  (2026), preprint.

## Glossary

| Term | Meaning |
|---|---|
| $\pi(x)$, $\operatorname{li}(x)$ | The number of primes up to $x$; the logarithmic integral $\int_2^x dt/\log t$, its main approximation |
| $\psi(x)$ | Chebyshev's function, $\sum_{p^k\le x}\log p$ |
| Dirichlet $L$-function | $L(s,\chi)=\sum\chi(n)n^{-s}$ for a character $\chi$ mod $q$; controls primes in progressions mod $q$ |
| Dedekind zeta function | The zeta function of a number field; factors into Dirichlet $L$-functions only when the field is abelian |
| Hecke, automorphic $L$-function | Wider families of $L$-functions not covered by the proof |
| Siegel-Walfisz theorem | Primes are equidistributed mod $q$ for $q$ up to a power of $\log x$ |
| Miller witness | A base $a$ that certifies $n$ is composite in the Miller-Rabin test |
| GUE | Gaussian unitary ensemble: random matrices whose eigenvalue spacings match those of the zeros numerically |
| $\Lambda$ | The de Bruijn-Newman constant; RH is the statement $\Lambda\le0$ |
| $\tilde O$ | Big-O with logarithmic factors ignored |

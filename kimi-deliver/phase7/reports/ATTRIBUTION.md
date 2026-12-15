# Phase 7 textbook attribution update

## Outcome

Both required comparisons remain **PENDING**. The exact primary statements have not been obtained and compared, so no attribution is upgraded from earlier phases. This is not a claim that Montgomery and Vaughan lack the cited results, nor a claim that the compact source proofs are incomplete.

## Primary material actually obtained

An official preview of H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory* was downloaded from

`https://api.pageplace.de/preview/DT0400.9780511254789_A23690678/preview-9780511254789_A23690678.pdf`.

The local copy is `.scratch/phase7/mv2007-official-preview.pdf`, **58 pages**, retained as a scratch source rather than a user-facing full-book artifact. Its SHA-256 is `4fdda5f0df33b0fea40d0a98a5f8b033de1f4843ce0d9296a0d97f4164f99a99`. It identifies the book, its authors and its 2007 publication metadata. Its contents list puts Section 15.1, "Applications of Landau's theorem", at page 463. The preview does not contain Corollary 11.19 or the statement of Lemma 15.1. The only hit for 15.1 is that contents line. Consequently, neither statement is inferred from the preview.

Searches for exact occurrences of Corollary 11.19 and Lemma 15.1 found secondary formulations and other authors' reading reports. Those are not substituted for primary text. No restricted-access mechanism, CAPTCHA or paywall was bypassed.

## `spine-data`: exact comparison still outstanding

The compact declaration is `exists_prime_modEq_one_log_mem`, `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:69-71`. It states: for `NeZero M` and $4\mid M$, eventually in real $W$ at infinity, for every $k>1$ with $M^k\le W^A$ and every $U\in[W,W^A]$, there exists a prime $p\equiv1\pmod{M^k}$ with $\log p\in[U,U+W]$. It is described in the module as a weak form of Siegel-Walfisz and has a direct proof elsewhere in that file, not `sorry`.

That declaration is used in `New/Data/DataExist.lean:56`. The constructor at lines 49-108 remains expanded at its named-input dependency level. What remains unverified is the exact primary Corollary 11.19 comparison, including eventual uniformity, arbitrary positive constant, progression modulus, logarithmic interval normalization and the relation between the compact hypotheses and the book's hypotheses. The expected comparison is not made to the primary text just because a secondary excerpt identifies Corollary 11.19 with progressions.

## `spine-landau`: exact comparison still outstanding

The compact hypotheses at `src/Lib/Analytic/Landau/PolarLandau.lean:34-36,88-89` are:

- $\beta>0$;
- $E$ is measurable and $|E(v)|\le Ce^v$ for every $v\ge0$;
- $\Phi$ is meromorphic and equals $\int_0^\infty E(v)e^{(1-s)v}\,dv$ for $\Re s>2$;
- $(s-1)\Phi(s)$ is analytic on $\Re s\ge1$;
- for every $\rho$ with $\Re\rho>0$, the punctured limit of $(z-\rho)\Phi(z)$ is $r(\rho)$;
- for every real $x>\beta$, $\Re r(x)\ge0$;
- eventually $E(v)\le e^{(\beta-1)v}$.

The conclusion is $r(\rho)=0$ whenever $\Re\rho>\beta$. Any book comparison must also track the source proof's measure with density $K e^{\beta v}-E(v)e^v$, its complex moment generating function, the endpoint normalization chosen at `PolarLandau.lean:90-136`, and the signs of the residue channels. The original book's Lemma 15.1 wording has not been seen here. Rubinstein's Lemma 1.1 and secondary Landau formulations do not substitute for that primary comparison.

## Conclusion for grading and the referee packet

The two tasks remain PENDING and will be listed explicitly in `DEEP-INPUTS.md` and `REFEREE-PACKET.md`. They do not demote a repaired local eight-part report whose proof dependencies are stated exactly, but they prevent any statement that the complete external-attribution audit is finished. No book theorem, corollary number or page is quoted from memory.

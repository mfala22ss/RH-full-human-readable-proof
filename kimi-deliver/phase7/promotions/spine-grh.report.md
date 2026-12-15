# 1. Statement in plain words

The continued Dirichlet functions in the theorem do not vanish strictly to the right of the critical line, with the principal pole excluded.

More exactly, `New.grh` proves `DirichletLNonvanishingRightOfHalf`, whose definition at `src/Statements.lean:6-8` is

$$
\forall q>0,\ \forall \chi \bmod q,\ \forall \rho,\qquad
\frac12<\Re\rho\ \land\ (\chi\ne1\ \lor\ \rho\ne1)
\Longrightarrow \operatorname{LFunction}(\chi,\rho)\ne0.
$$

The compact declaration is `New.grh` at `src/New/Main.lean:174-190`; the exported wrapper with the same proposition is `LFunction_ne_zero_of_half_lt_re` at `src/Main.lean:8`. All paths beginning with `src/` below are relative to the pinned compact source at commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

# 2. Objects, exact declarations, and exact locations

For dependency declarations not textually defined in compact, paths beginning with `Mathlib/` refer to the revision `56a005855ea17e0b0958f73ec801ae140b0a1679` recorded in compact `lake-manifest.json`. These are source declarations, not textbook citations.

| Object | Exact meaning used here | Lean declaration and file:line |
|---|---|---|
| The target | The universally quantified half-plane nonvanishing proposition, including its disjunctive principal-pole exception | `DirichletLNonvanishingRightOfHalf`, `src/Statements.lean:6-8` |
| A Dirichlet character | A `MulChar` on `ZMod q`, with nonzero modulus supplied by `[NeZero q]` | `DirichletCharacter`, `Mathlib/NumberTheory/DirichletCharacter/Basic.lean:37-39` |
| The ordinary continued function | `DirichletCharacter.LFunction χ s`, the meromorphic continuation defined through `ZMod.LFunction` | `DirichletCharacter.LFunction`, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:60` |
| The small parameter | $\varepsilon=((\Re\rho\sqcap1)-2^{-1})/51$, where $\sqcap$ is `min` | Local `set ε`, `src/New/Main.lean:175-176` |
| The cutoff | $\beta=8\varepsilon+2^{-1}$ | Instantiation at `src/New/Main.lean:181`; the general binder is in `entireL_ne_zero_of_primeError_le`, `src/New/Endgame/OneSidedCriterion.lean:28-30` |
| The enlarged modulus | $N_0=18480q$, so that $q\mid N_0$ | Construction at `src/New/Main.lean:177-183,186`; the `Parameters.N₀` field is at `src/New/Data/Different.lean:23-28` |
| The lifted character | $\chi_{N_0}=\chi.\mathrm{changeLevel}(q\mid18480q)$ | `DirichletCharacter.changeLevel`, `Mathlib/NumberTheory/DirichletCharacter/Basic.lean:63-69`; its compact use is `src/New/Main.lean:178` |
| The level formula | A finite product indexed by `N₀.primeFactors`, with local factor $1-\chi(p)p^{-s}$ | `DirichletCharacter.LFunction_changeLevel`, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:145-152` |
| Principality under a level change | `changeLevel h χ = 1` exactly when `χ = 1`, for nonzero target modulus | `DirichletCharacter.changeLevel_eq_one_iff`, `Mathlib/NumberTheory/DirichletCharacter/Basic.lean:78-90` |
| The function seen by the analytic criterion | `entireL χ` is `χ.LFunction` off the principal branch; on the principal branch it is the regularized `LFunctionTrivChar₁` | `entireL`, `src/Lib/General/NumberTheory/QuadField.lean:29-31` |
| Principal regularization | Away from one it is $(s-1)L(s,1)$; at one its updated value is the finite product $\prod_{p\mid N}(1-p^{-1})$ | `DirichletCharacter.LFunctionTrivChar₁`, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:334-340` |
| Nonvanishing of that regularization at one | The displayed residue product is nonzero | `DirichletCharacter.LFunctionTrivChar₁_apply_one_ne_zero`, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:341-344` |
| The prime remainder | `primeError d M x` is `lambdaSum d M 0 x - lambdaSum d M 1 x - log x / φ M - Re(logDerivMean d M 1)` | `primeError`, `src/New/Endgame/PrimeError.lean:36-39`; its inputs `lambdaClass`, `lambdaSum`, and `logDerivMean` are at lines `23-34` |
| The arithmetic bound | For suitable `Parameters`, eventually `primeError d N₀ x ≤ x^(8ε + 2⁻¹ - 1)` | `eventually_primeError_le_rpow`, `src/New/Main.lean:147-167` |
| The one-sided criterion | If $\beta>1/2$, `a` is a unit, and every prime in class `a` has the required congruence, coprimality, and eventual prime-error bound, then `entireL χ ρ ≠ 0` whenever $\Re\rho>\beta$ | `entireL_ne_zero_of_primeError_le`, `src/New/Endgame/OneSidedCriterion.lean:23-36` |
| The residue class | $a=9240q-1$ in `ZMod (18480*q)` | The `IsUnit` term at `src/New/Main.lean:182-183` |
| Why it is a unit | A right inverse gives `IsUnit`; here the right inverse is the class itself | `IsUnit.of_mul_eq_one`, `Mathlib/Algebra/Group/Units/Defs.lean:392-394` |
| Ring identities modulo the level | The cast of `n` to `ZMod n` is zero, and a natural cast is zero exactly when the modulus divides the natural number | `ZMod.natCast_self`, `Mathlib/Data/ZMod/Basic.lean:145`; `ZMod.natCast_eq_zero_iff`, `Mathlib/Data/ZMod/Basic.lean:519` |
| A prime package | Fields `N₀`, `d`, divisibility of `N₀` by 18480, primality of `d`, and the two congruence assertions `N₀ ∣ 2*(d+1)` and `¬ N₀ ∣ d+1` | `Parameters`, `src/New/Data/Different.lean:21-28`; construction at `src/New/Main.lean:186-188` |
| The congruence-seven instance | `PrimeSevenModEight d` packages primality and `d % 8 = 7` | `PrimeSevenModEight`, `src/Lib/General/NumberTheory/QuadField.lean:39-40`; `Parameters.instHeegD`, `src/New/Data/Different.lean:36-37` |
| The level used for coprimality | `towerDeg s = 3^(Nat.log 3 s + 5) * 2^s`, and `N₁ P s = P.N₀ * towerDeg s` | `towerDeg`, `src/New/Data/Different.lean:39-41`; `N₁`, lines `43-44` |
| The coprimality input | `(P.N₁ s).Coprime P.d` | `Parameters.coprime_N₁_d`, `src/New/Data/Different.lean:74-75`; its level-zero reduction is used at `src/New/Main.lean:189` |

Thus $q,\chi,\rho$ are the target data, $N_0,\chi_{N_0},a,\varepsilon,\beta$ are the local choices in `New.grh`, and $d,P$ are the prime and parameter record universally constructed for the criterion. No scalar from `one_square`, and no assertion about the modulus of a complex unit, occurs in this argument.

# 3. Why this step is needed

This is the final deduction from a scale-by-scale arithmetic estimate to an assertion about every character and every proposed zero. The preceding `eventually_primeError_le_rpow` is only for parameters of the special form specified by `Parameters`. It does not by itself mention an arbitrary modulus $q$, an arbitrary character $\chi$, or a point $\rho$. The present step supplies exactly that translation: arbitrary character to a suitable level, arbitrary zero real part to a cutoff $\beta<\Re\rho$, and every required prime to a valid `Parameters` record.

Alpöge's own code comments supply both the architecture and the local idea, and deserve the credit for them. The deduction sequence "star_inequality, then eventually_primeError_le_rpow, then grh" is at `src/New/Main.lean:75`. The reason for the denominator 51 is stated at lines `174-176`; the level and self-inverse class are identified at line `177`; and the role of each prime in that class is stated at lines `184-185`. The broader half-plane and principal-pole formulation is in the declaration comment at lines `169-173`.

After this step, `New.zeros_on_line` at `src/New/Main.lean:194-196` uses the half-plane result in its functional-equation argument, and `New.zeta_zeros_on_line` at lines `200-204` specializes the conclusion to zeta. The exported routes are `LFunction_eq_zero_re` and `riemannHypothesis` at `src/Main.lean:4-10`. This report claims no promotion for those downstream entries.

# 4. Motivating proof idea, before the algebra

Assume that a forbidden zero exists. First enlarge its modulus to a multiple of 18480. A finite Euler product relates the old and new continued functions, so the zero survives at the enlarged level. The class one less than half the enlarged modulus is chosen because its square is one. This gives a genuine self-inverse unit, while primes in that class have exactly the congruences required to build the arithmetic parameter package.

For every such prime, the earlier arithmetic theorem gives a one-sided prime-error bound with one common exponent. The one-sided analytic criterion turns that uniform bound into nonvanishing beyond the corresponding cutoff. Choosing the cutoff strictly between one half and the real part of the proposed zero therefore contradicts the transported zero. The cap at one in the definition of the small parameter is what keeps the arithmetic theorem's upper bound on that parameter valid even when the proposed zero is very far to the right.

# 5. Complete local proof, with every calculation

Write $r=\Re\rho$, $u=\min(r,1)$, and

$$
\varepsilon=\frac{u-\frac12}{51},\qquad \beta=8\varepsilon+\frac12,
\qquad N_0=18480q,\qquad B=9240q,
$$

so $N_0=2B$. The target hypothesis `hρ` gives $r>1/2$, and `pole` gives $\chi\ne1$ or $\rho\ne1$ (`src/Statements.lean:6-8`, `src/New/Main.lean:174`).

## 5.1 The epsilon and cutoff inequalities

From $r>1/2$ and $1>1/2$, `lt_min` gives $u>1/2$. Also `min_le_left` and `min_le_right` give $u\le r$ and $u\le1$. Consequently

$$
0<\frac{\varepsilon}{6},
\qquad
\varepsilon\le\frac{1-\frac12}{51}=\frac1{102}<\frac1{100},
\qquad
\frac12<\beta.
$$

These are precisely the positivity and upper-bound hypotheses consumed by `eventually_primeError_le_rpow` at `src/New/Main.lean:149-154`, and the strict lower cutoff required by `entireL_ne_zero_of_primeError_le` at `src/New/Endgame/OneSidedCriterion.lean:28-30`.

For the placement of the proposed zero, use $u\le r$ and $r-1/2>0$:

$$
\beta-\frac12=\frac8{51}\left(u-\frac12\right)
\le\frac8{51}\left(r-\frac12\right)<r-\frac12.
$$

Hence $\beta<r$. This proves all four facts checked independently by `grh_epsilon_bounds` in `checks/GRHChecks.lean:19-30`, without replacing the source proof by a checker.

## 5.2 Transport of the zero through the finite level product

The proof uses `dvd_mul_left q 18480`, so the hypotheses `q ≠ 0` and `N₀ ≠ 0` needed by `LFunction_changeLevel` are available. Invoking that theorem with exactly the target's `pole` disjunction yields

$$
\operatorname{LFunction}(\chi_{N_0},\rho)
=\operatorname{LFunction}(\chi,\rho)
\prod_{p\in N_0.\mathrm{primeFactors}}
 \left(1-\chi(p)p^{-\rho}\right)=0,
$$

because the first factor is the assumed zero. This is the calculation hidden by `src/New/Main.lean:178-180`. The index set is a `Finset`, so the correction is finite.

No nonvanishing assertion for the Euler factors is needed in this direction. Multiplying zero by any of those complex factors still gives zero. Nonvanishing would be needed to pull a zero at the larger level back to the smaller level, which this proof does not do.

## 5.3 Why the transported zero is a zero of `entireL`

There are two exhaustive cases, matching `rw [entireL]` at `src/New/Main.lean:178-180`.

1. If $\chi\ne1$, then `changeLevel_eq_one_iff` gives $\chi_{N_0}\ne1$. The definition `entireL` at `src/Lib/General/NumberTheory/QuadField.lean:29-31` therefore identifies `entireL χ_{N_0} ρ` with the ordinary `LFunction χ_{N_0} ρ`, which is zero by Section 5.2.
2. If $\chi=1$, the target's `pole` hypothesis forces $\rho\ne1$. Also $\chi_{N_0}=1$. At $\rho\ne1$, the `Function.update` in `LFunctionTrivChar₁` takes its non-updated branch, so

   $$
   \operatorname{entireL}(\chi_{N_0},\rho)
   =(\rho-1)\operatorname{LFunction}(\chi_{N_0},\rho)=0.
   $$

Thus the `induced` assertion at `src/New/Main.lean:178` is proved in both branches. At the excluded point $\chi=1,\rho=1$, this calculation would instead encounter `LFunctionTrivChar₁_apply_one_ne_zero`; that is why the exception is substantive rather than decorative.

## 5.4 The class square and the actual unit witness

Work in `ZMod N₀`, and write $a=B-1=9240q-1$ there. Direct expansion gives

$$
a^2-1=(B-1)^2-1=B^2-2B
  =N_0(4620q-1).
$$

Indeed $B^2=N_0(4620q)$ and $2B=N_0$. `ZMod.natCast_self (18480*q)` says that the cast of $N_0$ is zero, hence

$$
(9240q-1)^2=1\quad\text{in }\mathbb Z/N_0\mathbb Z.
$$

This is the exact computation discharged at `src/New/Main.lean:182` by `grind [natCast_self (18480*q)]`. Applying `IsUnit.of_mul_eq_one` with the same class as its right inverse now proves `IsUnit a`. The unit proof is therefore an exhibited inverse, not an assertion based on the words "unit class".

## 5.5 Every field of the parameter record for a prime in the class

Let $d$ be prime and suppose the criterion's equality identifies its cast with $a$, as at `src/New/Main.lean:182-183`. The constructor at lines `186-188` sets `P.N₀ = 18480q` and `P.d = d`.

1. **Divisibility and primality.** The term `⟨q,rfl⟩` proves `18480 ∣ 18480*q`, and `d.2` proves `d.Prime`. These fill `Parameters.dvd_N₀` and `Parameters.d_prime` at `src/New/Data/Different.lean:25-26`.
2. **The first congruence.** From $d\equiv B-1\pmod{N_0}$,

   $$
   2(d+1)\equiv2B=N_0\equiv0\pmod{N_0}.
   $$

   Converting the zero natural cast with `ZMod.natCast_eq_zero_iff` gives `N₀ ∣ 2*(d+1)`.
3. **The excluded divisibility.** If `N₀ ∣ d+1`, the same residue equality gives $B\equiv d+1\equiv0\pmod{N_0}$, so $N_0\mid B$. Since $B=9240q>0$ and $N_0=2B$, this says $2B\mid B$, impossible for a positive natural number. Equivalently, after the source's reassociation and cancellation by nonzero $q$ using `mul_dvd_mul_iff_right`, it would imply `18480 ∣ 9240`. This proves `¬ N₀ ∣ d+1`, filling the second half of `Parameters.d_congr` at `src/New/Data/Different.lean:28`.

The source implements these conversions at `src/New/Main.lean:186-188` with `natCast_eq_zero_iff`, `norm_cast`, reassociation, and `mul_dvd_mul_iff_right`. Both conjuncts are present; dropping the second would not construct this `Parameters` record.

The remaining pair required by the criterion is now supplied exactly as at `src/New/Main.lean:189-190`.

- `P.instHeegD.2` has type `d % 8 = 7`. The arithmetic behind `Parameters.instHeegD` at `src/New/Data/Different.lean:36-37` can be displayed directly: $18480=16\cdot1155$, so $N_0\mid2(d+1)$ implies $16\mid2(d+1)$, hence $8\mid d+1$, and therefore $d\equiv7\pmod8$.
- `towerDeg 0 = 3^5 = 243` by `src/New/Data/Different.lean:39-44`. The source term `(P.coprime_N₁_d 0).coprime_mul_right` reduces the coprimality from the level `N₁ P 0` to the required `N₀.Coprime d`. This uses the named source lemma `Parameters.coprime_N₁_d` at `src/New/Data/Different.lean:74-75`, rather than silently assuming coprimality from primality.
- Finally, Section 5.1 gives the two epsilon hypotheses. `eventually_primeError_le_rpow P` at `src/New/Main.lean:149-167` supplies the eventual bound with exponent $8\varepsilon+2^{-1}-1=\beta-1$.

Together these are exactly

$$
(d\bmod8=7\ \land\ N_0.\mathrm{Coprime}\ d)
\ \land\ \forall^{\mathrm{eventually}}x,\quad
\operatorname{primeError}(d,N_0,x)\le x^{\beta-1},
$$

which is the criterion's premise at `src/New/Endgame/OneSidedCriterion.lean:29-30`.

## 5.6 Application and contradiction

Instantiate `entireL_ne_zero_of_primeError_le` at $M=N_0$, the unit class $a$, and $\beta$. Sections 5.4 and 5.5 discharge its `ha` and `h` arguments, while Section 5.1 supplies both `1/2 < β` and `β < Re ρ`. Applied to $\chi_{N_0}$, the criterion returns `entireL χ_{N_0} ρ ≠ 0`. Applying that nonvanishing to `induced` gives the required contradiction, exactly as `refine ... _ induced` at `src/New/Main.lean:181-190` specifies.

Inside that earlier criterion, the same hypotheses have definite uses: `exists_entireL_quadTwist_ne_zero` at `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193-206` uses $\beta>1/2$, the unit class, and the congruence-coprimality package; `isPolar_primeError` at `src/New/Endgame/PrimeError.lean:69-71` uses `d % 8 = 7` and `M.Coprime d`; and `IsPolar.landau` uses the eventual one-sided bound. No premise is obtained merely by invoking the criterion's conclusion.

# 6. Computed toy examples

These are explicitly toy finite calculations. They do not construct the analytic theorem's data, prove nonvacuity of any definition, or serve as evidence about an actual zero.

First take $r=4/5$. Exact rational arithmetic gives

$$
u=\frac45,\qquad
\varepsilon=\frac{\frac45-\frac12}{51}
=\frac{\frac3{10}}{51}=\frac1{170},
$$

and therefore

$$
8\varepsilon+\frac12=\frac8{170}+\frac{85}{170}
=\frac{93}{170}<\frac{136}{170}=\frac45.
$$

Also $\varepsilon/6=1/1020>0$, $1/170<1/100$, and $93/170>85/170=1/2$. These are the exact requested values, not decimal approximations. The Lean examples at `checks/GRHChecks.lean:31-40` elaborate the equalities and strict comparisons under Lean 4.33.1.

Independently, take $q=1$. Then $N_0=18480$, $B=9240$, and $a=9239$. The square calculation is

$$
9239^2=85359121=18480\cdot4619+1,
$$

so its residue modulo 18480 is exactly one. Moreover $d=9239$ is prime by exhaustive trial division through 96, and

$$
d+1=9240,\qquad 2(d+1)=18480=N_0,
$$

so $N_0\mid2(d+1)$ while $N_0\nmid d+1$. The computed residue is $d\bmod8=7$, and the computed greatest common divisors are

$$
\gcd(18480,9239)=1,
\qquad \gcd(18480\cdot243,9239)=\gcd(4490640,9239)=1.
$$

These integer calculations and exact rational assertions were run by `python3 checks/numerical.py`, which exited zero and wrote `checks/numerical.json`. They illustrate the constructor and unit calculations; they are not a toy instance of an analytic zero.

# 7. What fails when a hypothesis is removed

- **Remove $r>1/2$.** At $r=1/2$ in the capped range, $u=1/2$ and $\varepsilon=0$, so both $0<\varepsilon/6$ and $\beta<r$ fail. For smaller $r$, the displayed epsilon is negative. The upper bound alone does not place $\rho$ to the right of the cutoff.
- **Remove the cap at one.** With the uncapped choice $\varepsilon=(r-1/2)/51$ and toy $r=2$, one gets $\varepsilon=1/34>1/100$. Thus the hypothesis required by `eventually_primeError_le_rpow` can fail for large $r$. This is the specific job of `ρ.re ⊓ 1` at `src/New/Main.lean:176`.
- **Replace 51 by 8 in the last comparison.** For $r\le1$, one would have $u=r$ and hence $\beta=r$, violating the criterion's strict `β < ρ.re`. The slack $8/51<1$ is essential to Section 5.1.
- **Remove `[NeZero q]`.** The level formula requires nonzero source and target moduli. At $q=0$, `N₀=0` also cannot satisfy `N₀ ∣ 2*(d+1)` for a natural prime $d$, and the positivity of $B$ used to exclude `N₀ ∣ d+1` disappears.
- **Drop divisibility by 18480 or the chosen congruence class.** The constructor at `src/New/Main.lean:186-188` no longer establishes `Parameters.dvd_N₀` and `Parameters.d_congr`. In particular, the deduction $8\mid d+1$ and the exact parameter arithmetic needed for `eventually_primeError_le_rpow` are unavailable.
- **Drop `IsUnit a`.** `exists_entireL_quadTwist_ne_zero` receives `ha` at `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193-196`, and its proof uses `not_summable_residueClass_prime_div ha` at line `198`. The zero-density comparison therefore loses the residue-class prime input used to choose a good twist. Postulating unitness instead of proving $a^2=1$ would leave the exact local gap this repair was meant to close.
- **Drop only the second `d_congr` conjunct.** The deduction $d\bmod8=7$ displayed above uses the first conjunct, but `Parameters` still cannot be constructed without `¬N₀ ∣ d+1`. The second assertion is a structural input to the subsequent arithmetic development, not redundant merely because the short modulo-eight calculation does not use it.
- **Drop coprimality of $d$ and $N_0$.** The explicit premise of `isPolar_primeError` at `src/New/Endgame/PrimeError.lean:69` and the premise delivered to `exists_entireL_quadTwist_ne_zero` at `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:194-196` are missing. A large prime not dividing the level is not interchangeable with an arbitrary prime in an unchecked residue class.
- **Drop the principal-pole disjunction.** At $\chi=1,\rho=1$, `LFunction_changeLevel` loses the hypothesis `χ ≠ 1 ∨ ρ ≠ 1`, and the regularized value is nonzero by `LFunctionTrivChar₁_apply_one_ne_zero`. The two-case zero-transport proof therefore cannot be extended by ignoring this point.
- **Drop the level-product or regularization step.** The criterion concerns `entireL`, whereas the target hypothesis concerns `LFunction`. Without `LFunction_changeLevel`, `changeLevel_eq_one_iff`, and the non-updated principal branch at $\rho\ne1$, there is no identified zero to feed to the criterion's conclusion.
- **Drop $\beta<r$ or the eventual prime-error estimate.** The first prevents placement of this particular $\rho$ in the criterion's half-plane; the second removes the one-sided Laplace input to `IsPolar.landau`. Neither can be recovered from the residue-class algebra alone.

# 8. Exact remaining deep inputs and self-review

At the stated dependency level, the local proof at `src/New/Main.lean:174-190` is closed by Sections 5.1 through 5.6. The following earlier results remain deep inputs rather than being reproved here:

1. `eventually_primeError_le_rpow`, `src/New/Main.lean:149-167`: its construction of admissible data uses `exists_data`, `src/New/Data/DataExist.lean:47-108`; its second-scale choice uses `IsPolar.exists_window_sub_mul_le`, `src/New/Endgame/OneSidedCriterion.lean:69-99`; its arithmetic estimate uses `star_inequality`, `src/New/Main.lean:121-145`; and its normalized remainder identity is `Data.remainder_eq`, `src/New/Endgame/ShortAndEnough.lean:84-112`. The final scale absorption is part of the same `src/New/Main.lean:161-167` calculation. The Phase 5 record lists `spine-one-sided` and `spine-landau` as the dependencies of the following GRH entry; the Phase 6 one-sided report was read separately rather than treating the old summary as proof.
2. `entireL_ne_zero_of_primeError_le`, `src/New/Endgame/OneSidedCriterion.lean:28-36`: specifically `exists_entireL_quadTwist_ne_zero` at `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193-206`, including its quadratic zero-density and residue-class prime inputs; `isPolar_primeError` at `src/New/Endgame/PrimeError.lean:69-111`, including its finite-prime Laplace calculation and residue formula; and `IsPolar.landau` at `src/Lib/Analytic/Landau/PolarLandau.lean:84-136`. Their separate exposition repairs are not promoted by this report.
3. `Parameters.coprime_N₁_d`, `src/New/Data/Different.lean:74-75`, and the quadratic-field facts on which it rests. The local step verifies its level-zero use, not a new proof of that number-theoretic input.
4. `DirichletCharacter.LFunction_changeLevel`, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:124-161`: its proof uses identity of analytic continuations and the convergent-series level formula. This report expands the finite-product consequence at the exact point of use, but does not redo analytic continuation.

No external outline, book theorem number, page reference, or analogy is used to close any of these inputs. The bibliographic comments in compact are not treated as verified evidence here.

**Validation and limits.** `lean --version` reported Lean 4.33.1 before the focused checks. The final command `lean checks/GRHChecks.lean` exited zero and produced `checks/GRHChecks-attempt3.log`; `grh_class_mul_self` uses `propext` and `Quot.sound`, and `grh_epsilon_bounds` additionally uses `Classical.choice`. These are module-independent `Mathlib` checks, not a pinned Lean 4.35 compact replay. Two earlier cast-handling scripts failed and remain in `checks/GRHChecks-attempt1.log` and `checks/GRHChecks-attempt2.log`; the cap of three failed attempts was not reached, and the details are in `attempts.md`. The successful Python exact-rational and integer run is in `checks/numerical.log` and `checks/numerical.json`.

**Self-review.** Parts 1 through 8 are substantive and in the required order. The unit witness, all epsilon inequalities, finite level transport, both principal-character branches, every `Parameters` field, the toy calculations, hypothesis failures, and remaining deep inputs are explicit. This is an AI-drafted local self-review, not independent referee approval, not a global compact build, and not a coordinator grade promotion.

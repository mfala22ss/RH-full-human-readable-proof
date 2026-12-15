# `ch3-ribet`: normaliser and nonunit residual resolved

## Scope

Checked against pinned compact `RibetFirstOrder.lean:171-184`, especially `K` at lines 178-180 and the `IsLocalRing.nonunits_add` / `linear_combination` step at lines 181-184. No literature input is needed.

## Attempt 1: successful

The accepted Phase 4 report had already expanded the determinant, Fitting, coefficient, and valuation parts at lines 91-245. The remaining step was the scalar normaliser evaluation and the nonunit argument. I used a small Lean model with the same `Finsupp.linearCombination` and `ribetNormaliser` definitions to make the simplifier display the expression, then compiled the annihilation identity directly with Lean 4.33.1. The file is `work/phase5/ribet-k/NormaliserModel.lean`; its log is `work/phase5/ribet-k/core.log`.

## Exact normaliser evaluation

Write $y=y_\pi$, $\xi=\xi_e$, and let $m$ be the scalar in the assumed coboundary relation. Multiplicativity and `hγ` give $\xi(\gamma_\pi a)=\xi(a)$. Define
$$r=\sum_{g}n_g(\xi(g)-1).$$
After applying $\Psi$ to
$$\omega=[\gamma_\pi a]-y[a]+p_0C\sum_g n_g[g],$$
the defining relation for $\Psi(z(g))$ gives
$$\boxed{\Psi(\omega)=\bigl((\xi(a)-1)(1-y)+p_0Cr\bigr)m.}$$
The Lean model displays the same expression in its ungrouped form
$$\Psi(\omega)=\bigl(\xi(a)-1-y(\xi(a)-1)+p_0Cr\bigr)m.$$
The first two terms combine as $(1-y)(\xi(a)-1)m=-(y-1)(\xi(a)-1)m$. This is `K` at lines 178-180; there is no hidden sign change.

The choice of `w` supplied by the character-difference divisibility satisfies
$$C=(\xi(a)-1)w.$$

## The module equality and the first nonunit

The `hω` relation and `LinearMap.map_smul` yield
$$(\xi(g)-1)\Psi(\omega)=0.$$
Substitution of `K` therefore gives
$$(\xi(a)-1)(1-y)(\xi(g)-1)m+p_0Cr(\xi(g)-1)m=0.$$
Using $C=(\xi(a)-1)w$ and commutativity, this is exactly
$$\boxed{(y-1-p_0wr)(\xi(a)-1)(\xi(g)-1)m=0.}$$
The compiled `calc` block proves the equivalent identity
$$(y-1-p_0wr)(\xi(a)-1)(\xi(g)-1)m=-(\xi(g)-1)\Psi(\omega).$$
Consequently, if $y-1-p_0wr$ were a unit, cancellation in `IsUnit.smul_eq_zero.mp` would force
$$(\xi(a)-1)(\xi(g)-1)m=0,$$
contrary to the nonzero assumption `b`. Thus $y-1-p_0wr\in\operatorname{nonunits}(O)$. This is the first argument of `IsLocalRing.nonunits_add`.

## The second nonunit and contradiction

The source hypothesis `hlt : b₀ < addVal O p₀` makes $p_0$ a nonunit. The multiplicative valuation rules used by
`by simp [← addVal_eq_zero_iff, hlt.ne_zero]` show that $p_0wr$ is also a nonunit: if it were a unit, every factor, including $p_0$, would be a unit and its valuation would vanish.

`IsLocalRing.nonunits_add` now gives
$$y-1=(y-1-p_0wr)+p_0wr\in\operatorname{nonunits}(O),$$
which contradicts `hy π : IsUnit (y-1)`. This proves the required scalar-torsion condition in the channel hypothesis `hb`.

## Acceptance status

The residual at `RibetFirstOrder.lean:171-184` is closed. Combined with the accepted Phase 4 expansion at lines 91-245, `ch3-ribet` now satisfies the source-exposition acceptance test. It remains self-review, not independent referee approval or a compact Lean 4.35.0 replay.

# Phase 4 report: `spine-volume`

## 1. Chosen label and exact blocker

**Label:** `spine-volume` (`Data.volume_iota_eq_prod_liftVolume`).

**Source reviewed:** pinned `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` (confirmed with `git rev-parse HEAD`). The relevant declaration is `src/New/Rows/RowVolume.lean:37-58`.

**Exact blocker.** At `RowVolume.lean:44-46`, the proof writes

```lean
choose _ k _ t K using
  (exists_isTriangle ..).choose_spec.inner_weightedChain_eq ...
```

The missing exposition is not the final determinant simplification. It is the proof of `K`: why an appropriately weighted chain has a Gram form whose determinant is the product of the first-arrow Hecke determinants, why its scalar costs at most $m^2$ squares, and how the concrete Hecke--Rallis pairing supplies the hypothesis `hS`. This requires expanding `IsTriangle.weightedChain_descent` and `IsTriangle.inner_weightedChain_eq` in `TriangleNorms.lean:36-43,54-66`.

This report derives that induction explicitly, including the zero-scalar branch, and then checks its specialization and the ensuing constant normalization. It does not reprove the analytic exchange theorem or `one_square`.

## 2. Corrected plain statement

Put $m=D.m$ and $r=D.rowDim=\dim_{\mathbb C}D.rows$. For $\vartheta:D.MFoldTwist$, define

\[
 \lambda_j(\vartheta)=D.liftVolume\ \vartheta\ j
 =((D.goodLift\ (\vartheta.pow\ j)\ j).normDet:\mathbb C)^2,
\]
\[
 \Theta_\vartheta=D.iotaAtLevel\ \vartheta\circ D.rows.subtype,
 \qquad
 \mathfrak z(\vartheta)=((\Theta_\vartheta).normDet:\mathbb C)^2.
\]

The theorem asserts that there is a **scalar-valued function** $c:D.MFoldTwist\to\mathbb C$ such that:

1. $c$ satisfies `D.CostsSquares (m*m) c`;
2. for **every** $\vartheta:D.MFoldTwist$, $\mathfrak z(\vartheta)\ne0$; and
3. for every such $\vartheta$,
   \[
   \mathfrak z(\vartheta)=\|c(\vartheta)\|^r
       \prod_{j=1}^{m}\lambda_j(\vartheta).
   \]

Two wording corrections matter:

* “A constant function $c$” should mean “a function giving a scalar $c(\vartheta)$,” **not** a function constant in $\vartheta$. The explicit $c$ below generally varies with $\vartheta$.
* The statement does not say that the intermediate weighted-chain scalar $k(\vartheta)$ is nonzero, and no such nonvanishing is needed in the induction. In particular, it gives no new nonvanishing proof for the sequential scalar in `one_square`.

For clarity, `CostsSquares` is the quantitative assertion (`CostOfSquares.lean:14-18`) that for every fit family $\theta$,

\[
 D.HeightLe\;\bigl(m^2(2D.tD.x^{999})\bigr)\;
 \left(\iota\mapsto\left\|c(\theta\iota)/c(1)\right\|^{-2}\right).
\]

The product over `Icc 1 m` in the formal statement is exactly the displayed $j=1,\dots,m$ product; no extra power $\vartheta^j$ should be inserted outside `liftVolume`, since that power is already in its definition (`RowVolume.lean:21-23`).

## 3. Step-by-step derivation

### 3.1 The abstract triangle, with types and quantifiers

Following `TriangleNorms.lean:11-33`, let $F_{i,n}$ be complex inner-product spaces, and let

\[
 a^t_{i,n}:F_{i,n}\to F_{i,n+1},\qquad
 d^t_{i,n}:F_{i,n+1}\to F_{i+1,n}.
\]

Here $t:I$ is the twist parameter. There are linear isometries $j_i:V\to F_{i,0}$, positive natural weights $w(t,n)$, and a cost predicate $M(n,c)$. Suppressing $t$ when it is fixed, the weighted length-$n$ chain is

\[
 W_{i,n}=(w_{n-1}a_{i,n-1})\circ\cdots\circ(w_0a_{i,0}),
 \qquad W_{i,0}=\mathrm{id}.
\]

`IsTriangle` (`TriangleNorms.lean:20-27`) supplies the following.

* **Cost axioms.** $M(0,1)$, and $M(n,c)$, $M(n',c')$, $n+n'\le N$ imply $M(N,cc')$.
* **Square law.** Whenever $i+n+1<m$, there are functions $\beta$ and (under $G$) $\tau$ such that, for all $t,z,y$ of the indicated spaces,
  \[
  w_n\langle z,a_{i+1,n}d_{i,n}y\rangle
  =\overline{\beta}^{-1}w_{n+2}
    \langle z,d_{i,n+1}a_{i,n+1}y\rangle. \tag{SQ}
  \]
  Under $G$, $M(1,\beta)$ and $M(0,\tau)$. Also, for every $t,z$, there is an $x$ satisfying the two adjoint identities in `TriangleNorms.lean:25`: the first identifies $x$ as the adjoint image of $z$ under $a_{i,n+1}$, and the second is
  \[
  \langle d_{i,n}x,y\rangle
  =\tau\langle d_{i,n+1}z,a_{i+1,n}y\rangle. \tag{AD}
  \]
* **First-arrow laws.** For $i<m$, for every $t,y,z$,
  \[
  \langle z,a_{i,0}j_i y\rangle
  =\langle d_{i,0}z,j_{i+1}y\rangle, \tag{FA}
  \]
  and for every $t,y$ there is $v$ such that
  \[
  j_{i+1}v=d_{i,0}a_{i,0}j_i y,
  \qquad v=0\Longrightarrow y=0. \tag{NZ}
  \]

The order “for every $t,y$, there is $v$” is used below: $v$ may depend on both $t$ and $y$.

### 3.2 Descent through a weighted chain

We first expand `IsTriangle.weightedChain_descent` (`TriangleNorms.lean:36-43`). For $i+n<m$, it produces $\beta_n,\eta_n$ such that

\[
 W_{i+1,n}(d_{i0}a_{i0}y)
 =q_n\,d_{i,n}(W_{i,n+1}y),
 \qquad q_n=\frac{w_{n+1}}{w_1w_0\overline{\beta_n}}, \tag{D1}
\]
and
\[
 \langle z,a_{i,n}W_{i,n}j_i y\rangle
 =\eta_n\langle d_{i,n}z,W_{i+1,n}j_{i+1}y\rangle. \tag{D2}
\]
Moreover, under $G$, $M(n,\eta_n\beta_n)$.

**Base $n=0$.** Take $\beta_0=\eta_0=1$. Since $W_{i,1}=w_0a_{i,0}$ and $W_{i+1,0}=W_{i,0}=\mathrm{id}$, (D1) is immediate. Equation (D2) is exactly (FA), and $M(0,1)$ gives the cost assertion.

**Inductive step.** Assume (D1)–(D2) at length $n$, and apply (SQ)–(AD) to the next square, writing $b$ and $\tau$ for their scalars. Set

\[
 \beta_{n+1}=\beta_n b,\qquad \eta_{n+1}=\eta_n\tau.
\]

For the vector identity, begin with the induction hypothesis, then use (SQ) as an equality of vectors (its $z$ is arbitrary), and finally use $W_{i,n+2}=w_{n+1}a_{i,n+1}W_{i,n+1}$:

\[
\begin{aligned}
 W_{i+1,n+1}(d_{i0}a_{i0}y)
 &=w_nq_n\,a_{i+1,n}d_{i,n}(W_{i,n+1}y)\\
 &=q_n\overline b^{-1}w_{n+2}\,
       d_{i,n+1}a_{i,n+1}(W_{i,n+1}y)\\
 &=\frac{w_{n+2}}{w_1w_0\overline{\beta_n}\,\overline b}\,
       d_{i,n+1}(W_{i,n+2}y).
\end{aligned}
\]
Since $\overline{\beta_nb}=\overline{\beta_n}\,\overline b$, this is (D1) at $n+1$. Only the nonzero weights are cancelled; the identity remains valid when $b=0$.

For the adjoint identity, let $x$ be the adjoint image of $z$ supplied by (AD). Conjugate symmetry, $W_{i,n+1}=w_na_{i,n}W_{i,n}$, the induction hypothesis, and (AD) give

\[
\begin{aligned}
 \langle z,a_{i,n+1}W_{i,n+1}j_i y\rangle
 &=w_n\langle x,a_{i,n}W_{i,n}j_i y\rangle\\
 &=w_n\eta_n\langle d_{i,n}x,W_{i+1,n}j_{i+1}y\rangle\\
 &=w_n\eta_n\tau\langle d_{i,n+1}z,
             a_{i+1,n}W_{i+1,n}j_{i+1}y\rangle\\
 &=\eta_{n+1}\langle d_{i,n+1}z,W_{i+1,n+1}j_{i+1}y\rangle.
\end{aligned}
\]
The last step uses $W_{i+1,n+1}=w_na_{i+1,n}W_{i+1,n}$ and $w_n\ne0$.

Finally, $M(n,\eta_n\beta_n)$, $M(0,\tau)$, and $M(1,b)$ imply $M(1,\tau b)$ and then

\[
 M(n+1,(\eta_n\beta_n)(\tau b))
 =M(n+1,\eta_{n+1}\beta_{n+1}).
\]
This proves both the formula and its cost bound.

### 3.3 Injectivity, including zero descent scalars

`IsTriangle.eq_zero_of_weightedChain` (`TriangleNorms.lean:47-49`) is proved by the same induction, without assuming $\beta_n\ne0$.

At $n=0$, $W_{i,0}j_i y=0$ implies $y=0$ because $j_i$ is an isometry. For the successor, suppose $W_{i,n+1}j_i y=0$. Applying $d_{i,n}$ and using (D1) gives

\[
 W_{i+1,n}(d_{i0}a_{i0}j_i y)
 =q_n\,d_{i,n}(W_{i,n+1}j_i y)=0.
\]
If $v$ is supplied by (NZ), this says $W_{i+1,n}j_{i+1}v=0$. The induction hypothesis gives $v=0$, and (NZ) then gives $y=0$. This argument is valid even if $q_n=0$; no scalar is divided out.

### 3.4 The inner weighted-chain identity `K`

Now expand `IsTriangle.inner_weightedChain_eq` (`TriangleNorms.lean:54-66`). Besides the triangle, let $s:U\to V$ be a function and let $S_{t,i}$ be endomorphisms of $U$. Assume, for each $i<m$, every $t$, every $x:V$, and every $y:U$,

\[
 w_0\langle a_{i,0}j_i x,a_{i,0}j_i(sy)\rangle
 =\langle x,s(S_{t,i}y)\rangle. \tag{HS}
\]

The theorem says: for every $n,i$ with $i+n=m$, there is a function $\kappa_n$ such that $M(n^2,\kappa_n)$, and for every $t$ there is $T_{t,n,i}\in\operatorname{End}_{\mathbb C}U$ with

\[
 \det T_{t,n,i}=\prod_{k=i}^{m-1}\det S_{t,k}, \tag{DET}
\]
and, for all $x:V$ and $y:U$,
\[
\begin{aligned}
 &\langle W_{i,n}j_i x,W_{i,n}j_i(sy)\rangle\\
 &\qquad =\kappa_n(t)\frac{w_0w_1^n}{w_n}
      \langle x,s(T_{t,n,i}y)\rangle. \tag{G_n}
\end{aligned}
\]
The scalar $\kappa_n$ is chosen before the quantifier over $t$; $T$ may depend on $t$.

**Base.** For $n=0$ (hence $i=m$), take $\kappa_0=1$ and $T=\mathrm{id}$. The product is empty, the weight is $w_0/w_0=1$, and (G0) is just preservation of inner products by $j_i$. The cost is $M(0,1)$.

**Inductive setup.** Assume (G$n$) at $(n,i+1)$, with $\kappa_n$ and $T_n$. Take $\beta_n,\eta_n$ from (D1)–(D2), and let $z_t(x)$ denote the vector $v$ supplied by (NZ) for the first arrow applied to $j_i x$. Thus

\[
 j_{i+1}(z_t(x))=d_{i0}a_{i0}j_i x.
\]
Define $X=W_{i,n}j_i x$, $Y=W_{i,n}j_i(sy)$, and

\[
 X'=W_{i+1,n}j_{i+1}(z_t(x)),\qquad
 Y'=W_{i+1,n}j_{i+1}(sy),\qquad
 R=d_{i,n}a_{i,n}X.
\]
From (D1) and $W_{i,n+1}=w_na_{i,n}W_{i,n}$,

\[
 X'=q_nw_nR. \tag{R}
\]

**The case $\beta_n=0$.** In this case $q_n=0$, and (R) together with injectivity from §3.3 gives $z_t(x)=0$. Property (NZ) then gives $x=0$. Hence both sides of the desired Gram identity vanish. This is why the proof needs no nonvanishing assumption on the square scalar.

**The case $\beta_n\ne0$.** All weights are nonzero, so (R) gives $R=(q_nw_n)^{-1}X'$. Since the weights are real and $q_n=w_{n+1}/(w_1w_0\overline{\beta_n})$,

\[
 \overline{(q_nw_n)^{-1}}
 =\frac{w_0w_1\beta_n}{w_nw_{n+1}}. \tag{SC}
\]
Now apply the chain definition, (D2), (R), and the induction hypothesis (G$n$):

\[
\begin{aligned}
 &\langle W_{i,n+1}j_i x,W_{i,n+1}j_i(sy)\rangle\\
 &=w_n^2\langle a_{i,n}X,a_{i,n}Y\rangle\\
 &=w_n^2\eta_n\langle R,Y'\rangle\\
 &=\eta_n\beta_n\frac{w_0w_1w_n}{w_{n+1}}\langle X',Y'\rangle\\
 &=\eta_n\beta_n\kappa_n
   \frac{w_0^2w_1^{n+1}}{w_{n+1}}
   \langle z_t(x),s(T_ny)\rangle. \tag{M1}
\end{aligned}
\]
(The real weight $w_n$ appears squared because it scales both arguments.)

It remains to identify the last pairing. Using (FA), the definition of $z_t(x)$, the isometry $j_{i+1}$, and (HS),

\[
\begin{aligned}
 \langle z_t(x),s(T_ny)\rangle
 &=\langle j_{i+1}z_t(x),j_{i+1}s(T_ny)\rangle\\
 &=\langle d_{i0}a_{i0}j_i x,j_{i+1}s(T_ny)\rangle\\
 &=\langle a_{i0}j_i x,a_{i0}j_i s(T_ny)\rangle,\\
 w_0\langle z_t(x),s(T_ny)\rangle
 &=\langle x,s(S_{t,i}T_ny)\rangle. \tag{M2}
\end{aligned}
\]
Substitution of (M2) into (M1) yields exactly (G${}_{n+1}$) with

\[
 \boxed{\kappa_{n+1}=(\eta_n\beta_n)\kappa_n,\qquad T_{n+1}=S_{t,i}\circ T_n.}
\]
The weight cancellation is explicit:
\[
 w_n^2\cdot\frac{w_0w_1\beta_n}{w_nw_{n+1}}
 \cdot\frac{w_0w_1^n}{w_n}\cdot\frac1{w_0}
 =\beta_n\frac{w_0w_1^{n+1}}{w_{n+1}}.
\]

The cost input $M(n,\eta_n\beta_n)$ and induction input $M(n^2,\kappa_n)$ give

\[
 M((n+1)^2,\kappa_{n+1}),
 \qquad n+n^2\le(n+1)^2.
\]
Determinant multiplicativity gives

\[
 \det T_{n+1}=\det S_{t,i}\det T_n
 =\det S_{t,i}\prod_{k=i+1}^{m-1}\det S_{t,k}
 =\prod_{k=i}^{m-1}\det S_{t,k}.
\]
Thus both (DET) and (G$n$) follow. Taking $n=m$, $i=0$ is precisely the `K` produced at `RowVolume.lean:44-46`.

**Cost interpretation.** The recurrence is $n+n^2\le(n+1)^2$, not a count of exactly $m^2$ geometric turns. The guide’s “after $m^2$ turns” should be replaced by “the cost recurrence is padded to the uniform bound $m^2$.”

### 3.5 Supplying the concrete Hecke hypothesis `hS`

At `RowVolume.lean:39-46`, instantiate the triangle by `D.exists_isTriangle false` and set

\[
 S_{\vartheta,i}=C_i\bullet H_{\vartheta,i},
 \qquad H_{\vartheta,i}=D.heckeOnGood\ (D.spaceY\ 0)\ p_{\vartheta,i}.
\]
Here:

* $C_i$ comes from `D.hasSum_inner_triLift false` (`TriangleArrows.lean:77-82`), whose second summation formula has limit $w_0\langle a x,a y\rangle$;
* $A_j\ne0$ and the auxiliary-lift summation formula come from `auxLift_injective_and_hasSum_inner` (`CharacterLiftNorm.lean:113-132`);
* `exists_common_hecke_rallis` (`GoodFormTransfer.lean:27-30`) takes the two `HasSum` formulas and returns one Hecke algebra element $p_{\vartheta,i}$ expressing both bilinear forms.

Its first conclusion (`e` in `RowVolume`) says, in the notation above,

\[
 w_0\langle a_{i,0}j_i x,a_{i,0}j_i(sy)\rangle
 =C_i\langle x,s(H_{\vartheta,i}y)\rangle.
\]
By linearity of the inner product in its second argument, the right side is $\langle x,s((C_i\bullet H_{\vartheta,i})y)\rangle$. This is exactly (HS). The source expression `.trans (inner_smul_right ..).symm` at `RowVolume.lean:46` is precisely this rewriting, not an extra analytic step.

The second conclusion (`e'`) gives the corresponding single-lift pairing. It is used below. The analytic proofs of the two Rallis formulas remain named inputs; the blocker’s algebraic use of their exact statements is now explicit.

### 3.6 From `K` to the displayed volume formula

This section checks the normalization so that `K` is not left as an abstract identity disconnected from the theorem. Put

\[
 \delta_\vartheta=(D.auxPair\ \vartheta\ 1).gramFactor,
 \quad R_\vartheta=Nat.card\ (D.\mathfrak m\ \vartheta\ 0).ResRing,
 \quad \mathcal W=Nat.card\ (WeylIndex\ (D.Y\ m)\ D.columnsY).
\]

`stdLevelIndex_lastResLevel_eq` (`ChainNorms.lean:19-37`) gives fixed $\gamma$ and $l:\mathbb Z$ such that

\[
 I_\vartheta:=D.stdLevelIndex(D.lastResLevel\ \vartheta)
 =\gamma R_\vartheta^l\delta_\vartheta^m
   \frac{w_m}{w_0w_1^m}. \tag{IND}
\]
`inner_iotaAtLevel` (`ChainNorms.lean:42-47`) says
\[
 \langle\iota_\vartheta x,\iota_\vartheta y\rangle
 =I_\vartheta\mathcal W\langle W_{0,m}x,W_{0,m}y\rangle.
\]
Combining this with `K` from §3.4 makes the reciprocal weights cancel:
\[
 I_\vartheta\mathcal W\cdot k(\vartheta)\frac{w_0w_1^m}{w_m}
 =k(\vartheta)\gamma\mathcal W R_\vartheta^l\delta_\vartheta^m.
 \tag{CAN}
\]
Hence the chain Gram form is multiplication of the $T_\vartheta$ Gram form by
\[
 a_\vartheta=k(\vartheta)\gamma\mathcal W R_\vartheta^l\delta_\vartheta^m.
\]

The determinant lemma `normDet_sq_eq_pow_mul_det` (`RowVolume.lean:15-19`) is just
\[
 u^*u=aS\quad\Longrightarrow\quad \det(u^*u)=a^{\dim U}\det S;
\]
its proof compares Gram operators by testing against every pair of vectors. Applying it to $\Theta_\vartheta$, taking complex norms as the source does at `RowVolume.lean:52-54`, and using
\[
 \det T_\vartheta=\prod_{i=0}^{m-1}\det(C_iH_{\vartheta,i}),
 \qquad \det(C_iH_{\vartheta,i})=C_i^r\det H_{\vartheta,i},
\]
gives
\[
 \mathfrak z(\vartheta)
 =|a_\vartheta|^r\prod_{i=0}^{m-1}|C_i|^r h_{\vartheta,i},
 \qquad h_{\vartheta,i}=|\det H_{\vartheta,i}|. \tag{Z}
\]

For a single lift, the second common-Hecke identity (`e'`) and the same determinant lemma give
\[
 \lambda_{i+1}(\vartheta)
 =|A_{i+1}\delta_\vartheta|^r h_{\vartheta,i}. \tag{L}
\]
The dimension exponent is the same $r$ by `finrank_rows_eq_finrank_goodForms` (`GoodFormTransfer.lean:114-118`), and the determinant on $W_{i+1}$ is identified with that on $Y_0$ by `det_heckeOnGood_eq` (`GoodFormTransfer.lean:91-98`). The lift index $i+1$ and twist $\vartheta^{i+1}$ agree with `liftVolume`; the coefficient in (L) is exactly the `a'` coefficient supplied at `RowVolume.lean:41-43`.

Now define, exactly as in `RowVolume.lean:47-50`,
\[
 \rho=\left(\prod_{i=0}^{m-1}\frac{C_i}{A_{i+1}}\right)\mathcal W\gamma,
 \qquad c(\vartheta)=k(\vartheta)\rho R_\vartheta^l.
\]
Taking the product of (L) and comparing with (Z), with $A_j\ne0$ from `CharacterLiftNorm.lean:113-115`, yields
\[
\begin{aligned}
 \|c(\vartheta)\|^r\prod_{i=0}^{m-1}\lambda_{i+1}(\vartheta)
 &=|k\gamma\mathcal W R^l|^r
   \left(\prod_i|C_i|^r\right)|\delta|^{mr}
   \prod_i h_{\vartheta,i}\\
 &=\mathfrak z(\vartheta).
\end{aligned}
\]
Thus the common $\delta_\vartheta^m$ cancels by comparison of the two explicit expressions, not by an unjustified assumption that some exchange scalar is nonzero. The factors $C_i/A_{i+1}$ in the source formula are now accounted for. The index change between $i=0,\dots,m-1$ and $j=1,\dots,m$ is the `prod_Ico_add'`/`prod_range` normalization at `RowVolume.lean:51,55`.

The cost also matches. Since $k$ costs $m^2$ squares, while $\rho$ is twist-independent and $\|R_\vartheta^l\|^2=R_\vartheta^{2l}$, `CostsSquares.of_norm_sq_eq_mul_card_zpow` gives cost $0$ for $\vartheta\mapsto\rho R_\vartheta^l$ (`CostOfSquares.lean:31-38`). `CostsSquares.mul` (`CostOfSquares.lean:20-24`) therefore gives cost $m^2+0\le m^2$ for $c$.

Finally, `iotaAtLevel_injective` (`ChainNorms.lean:49-55`) and injectivity of the row subtype make $\Theta_\vartheta$ injective. By `normDet_eq_zero_iff_ker_ne_bot`, $\mathfrak z(\vartheta)\ne0$. This nonvanishing does not depend on proving $k(\vartheta)\ne0$. Each `goodLift` is likewise injective by `auxLift_injective` (`CharacterLiftNorm.lean:145-148`), but this is not used to smuggle a nonvanishing assumption into the weighted-chain induction.

## 4. Exact source map

| Mathematical step | Exact pinned source |
|---|---|
| Scalar $S=C_iH$, two first-arrow summation inputs | `RowVolume.lean:39-43` |
| `K`, its cost and determinant product | `RowVolume.lean:44-46`; `TriangleNorms.lean:51-66` |
| Gram-to-determinant identity | `RowVolume.lean:15-19` |
| Definitions of $\lambda_j$, $\Theta$, $\mathfrak z$ | `RowVolume.lean:21-30` |
| Explicit final $c$ and cost multiplication | `RowVolume.lean:47-50`; `CostOfSquares.lean:14-24,31-38` |
| Single-lift and chain determinant identities | `RowVolume.lean:52-56` |
| Final product/field normalization | `RowVolume.lean:55-58` |
| Triangle axioms, including quantifier order | `TriangleNorms.lean:20-27` |
| Weighted chain definition | `TriangleNorms.lean:29-31`; `LocalHomUnit.lean:87-90` (`compUpTo`) |
| Descent induction (D1)–(D2) and its cost | `TriangleNorms.lean:36-43` |
| Chain injectivity and the zero-scalar-safe argument | `TriangleNorms.lean:45-49` |
| Concrete triangle exists; first-arrow construction | `TriangleArrows.lean:110-128` |
| Two uses of `one_square` inside the square-law construction | `TriangleArrows.lean:129-188`, especially `141-144` |
| First-triangle-arrow Rallis sum | `TriangleArrows.lean:74-106` |
| Common Hecke operator from two Rallis sums | `GoodFormTransfer.lean:23-47` |
| Equality of Hecke determinants and dimensions | `GoodFormTransfer.lean:91-98,114-118` |
| Auxiliary-lift sum and $A_j\ne0$ | `CharacterLiftNorm.lean:108-132` |
| Auxiliary-lift injectivity | `CharacterLiftNorm.lean:145-148` |
| `gramFactor` and `rallisTerm` definitions | `CharacterLiftNorm.lean:77-86` |
| Level-index/weight identity (IND) | `ChainNorms.lean:16-37` |
| Chain pairing and injectivity | `ChainNorms.lean:39-55` |
| Weights as finite general-linear-group orders | `PairTensorData.lean:90-92` |
| Rows and row dimension | `GoodIdempotent.lean:113-121` |
| `goodLift` definition | `FitTwists.lean:233-237` |

The accepted snapshot `selected-proofs/98ca9da9-b113-5720-b4d2-eaea2d0841ac.solution.lean` was also inspected. Its extracted content has `TriangleNorms` at lines 1266-1296 and `RowVolume` at lines 1463-1484 (modulo the `GRHLean` namespace and renamed final theorem). It contains the same compact tactic proof, not an additional human derivation. Its submission record reports `ACCEPTED` on 2026-11-29; that is evidence about that accepted artifact, not a local compact replay.

## 5. Verification, external inputs, and remaining caveats

### Verified directly in this report

* Both abstract inductions in `TriangleNorms.lean`, including scalar formulas, quantifier order, nonzero-weight cancellations, determinant recursion, and the $\beta_n=0$ branch.
* The concrete deduction of (HS) from the first conclusion of `exists_common_hecke_rallis`.
* The cancellation (CAN), the explicit formula for $c$, the single-lift/chain normalization (L)/(Z), and the cost-$0$ residue-ring factor.
* Local scalar checks in [`scalar-checks.lean`](scalar-checks.lean): the descent quotient update, the successor Gram-scalar cancellation, and $n+n^2\le(n+1)^2$. Running `lean scalar-checks.lean` with the VM’s Lean 4.33.1 exited `0`. File SHA-256: `b513d2b3d37bb053060983350463483e7fd1b954c5471c804b4e64139ececea9`.

These checks support the displayed algebra; they do not by themselves establish human readability, and they are not a replay of the compact development.

### Named inputs not reproved here

1. `D.exists_isTriangle` itself (`TriangleArrows.lean:113-188`). Its proof invokes `one_square` twice. The exposition blocker for that analytic result remains with `ch3-one-square`; the related custom exchange normalization remains with `ch3-exchange`.
2. The Rallis summation formulas in `hasSum_inner_triLift` and `auxLift_injective_and_hasSum_inner`, the common-Hecke theorem, determinant/dimension transfer, and the level-index formula. Their exact statements and uses are mapped above, but their proofs are outside this entry’s blocker.
3. `iotaAtLevel_injective`, used for the separately stated nonvanishing of $\mathfrak z$.

The possibly zero `one_square` scalar remains allowed. Neither the descent induction nor the successor Gram induction assumes it is nonzero: the former needs no inversion of the square scalar, and the latter handles $\beta_n=0$ using injectivity. No conclusion that the sequential `one_square` constant is nonzero follows.

No new literature theorem/page match is asserted. In particular, the saved citation audit records Gan--Qiu--Takeda Theorem 1.2(ii) as related but not a drop-in match for the custom `one_square` normalization; this report does not use that paper as a substitute for the source argument.

The compact Lean 4.35.0 project was not built locally, and the large accepted 4.33.1 solution was not recompiled here. No shared artifact was edited and no platform action was taken.

## 6. Recommendation

**Recommend `CHECKED` for `spine-volume`, as a local exposition status.** The precise residual identified in `GAPS.md`—the inner weighted-chain identity `K` at `RowVolume.lean:44`—has a complete source-mapped derivation above, including the previously opaque descent induction, Hecke hypothesis, zero-scalar case, determinant product, cost recurrence, and normalization used immediately afterward.

This recommendation does **not** promote the entire dependency graph. `ch3-one-square` and `ch3-exchange` should remain `INFERRED` until their own analytic/numerical blockers are resolved. It also does not assert a new proof of RH or GRH, a compact kernel replay, or nonvanishing of the `one_square` scalar. The replacement prose should specifically remove “after $m^2$ turns” in favour of the proved cost recurrence $n+n^2\le(n+1)^2$.

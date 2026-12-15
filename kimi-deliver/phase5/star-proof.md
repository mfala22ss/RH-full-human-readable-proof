## Proof of the star inequality at `New/Main.lean:121-146`

Let $D$ be admissible data and write $d=\operatorname{rowDim}(D)>0$, $R=D.\operatorname{remainder}$, $m=D.m$, and $B_0=D.\operatorname{budget}$. Put
$$L=\log(b)B_0,\qquad H=\operatorname{mainHeight}-mR+L.$$
The source's `def_h` is an equality, not an estimate or an assumed sign for $H$.

### 1. The family supplied by A and B

`exists_family_covolumeSq_le` chooses an independent family $y:\operatorname{Fin}n\to D.\operatorname{rows}$ with three properties:

- $(1-4/b^2)d\le n$, so $0\le d-n\le4d/b^2$;
- an index bound $2\delta\le10d\log(1+b^2)B_0$;
- a covolume bound indexed by $H$, namely the covolume squared of the lifted family is at most $\exp(nH)$.

Independence matters because `integral_forms_long` applies to precisely this kind of family. The lower dimension estimate is separately used to control the factor $d-n$; it is not hidden in the covolume estimate.

### 2. Theorem C and the first comparison

Apply `integral_forms_long` to that family. It gives
$$d(\operatorname{mainHeight}-3L)\le dH+(d-n)(-H)+2\delta.$$
This is the first inequality in the `calc` block called `both`. It is the only place where the lower-bound theorem is needed. At this point $dH$ is still present on the right; no cancellation has yet occurred.

### 3. Charge the missing dimensions and indices

The crude estimate gives
$$-H\le b^2x^{99}.$$
Because $0\le d-n\le4d/b^2$, multiplication yields
$$(d-n)(-H)\le4dx^{99}.$$
Nonnegativity is checked from the cardinality bound, not assumed from notation. Substitution into Theorem C and use of the index bound gives
$$d(\operatorname{mainHeight}-3L)
 \le dH+4x^{99}+10d\log(1+b^2)B_0.$$
The last term is exactly $2\delta$ replaced by its upper bound, not a new independent error term.

### 4. Divide by the positive row dimension

Since $d>0$, divide the preceding inequality by $d$ and substitute $H=\operatorname{mainHeight}-mR+L$. The common $\operatorname{mainHeight}$ terms give the algebraic identity
$$mR-4L\le4x^{99}+10\log(1+b^2)B_0,$$
which is equivalent to
$$mR\le4L+4x^{99}+10\log(1+b^2)B_0.$$
This explains why $dH$ disappears instead of being bounded a second time. Positivity of $d$ is what makes `le_of_mul_le_mul_left both d0` valid.

### 5. Absorb the error terms

Finally `D.le_of_hasLogBound` absorbs the remaining powers and logarithms into $\log(b)^2B_0$. The conclusion is literally
$$mR\le\log(b)^2B_0.$$
It is an upper bound for the weighted nonsplit-prime remainder, not a lower bound, a square-root estimate, or a claim of positivity for `mainHeight`, $R$, or either error contribution separately. The proof uses positivity only in the two required places: division by $d$ and the scale package that performs the final absorption.

The numerical example in part 6 checks this direction before the general absorption: with $d=2$, $\operatorname{mainHeight}=50$, $mR=10$, $L=3$, $n=1$, and $\delta=24$, one gets $H=43$ and $82\le91$. After replacing the index and logarithmic costs in that example, $10\le54$, which is the target bound with $\log b=3$ and $B_0=6$.

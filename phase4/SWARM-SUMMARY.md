# Phase 4 swarm: summary of what came back (2026-12-15)

Source: Kimi K3.1 Pro "Ultramath" swarm run, pasted into chat by the user on 2026-12-15.
The full reports live only in Kimi's workspace (`.ultramath/smxoe4jkm/m1..m8/` and
`work/phase4/STATUS.md`). They are NOT in this repo yet; phase 5 step 1 exports them.

> Update, 16 Dec 2026: the eight reports and their Lean checks are now in
> [`kimi-work/phase4-swarm/`](../kimi-work/phase4-swarm/).

Run: 8 agents, 8 reports accepted, 1 dead end, 11 findings, 432 of 1,920 model calls used,
"6 direction registrations declined" (not explained in the output).

| Entry | Verdict | What is still open |
|---|---|---|
| spine-data | supports CHECKED | analytic prime-window theorem is a named input; Behrend attribution unverified |
| spine-volume | supports CHECKED | nothing local; does not imply kappa nonzero in one_square |
| ch1-quad-twist | supports CHECKED | Jutila is background, not a direct match |
| ch3-one-square | supports CHECKED | kappa may be zero; the caveat is mandatory |
| spine-landau | stays INFERRED | comparison with Montgomery and Vaughan Lemma 15.1 not done |
| ch2-energy | stays INFERRED | packet hypotheses and sieve normalisation, [Moments.lean:131-182](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L131-L182) |
| ch3-ribet | stays INFERRED | normaliser K and module equality, [RibetFirstOrder.lean:178-184](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/RibetFirstOrder.lean#L178-L184) |
| ch3-exchange | stays INFERRED | top StdExchange period, one-plane descent, exists_equalRankThetaRatio_value |

If integrated: 32 CHECKED and 13 INFERRED (phase 2 was 28 and 17). The guide and PDF were
NOT regenerated in this run.

## Caveats (our analysis, not Kimi's)

1. Every verdict is Kimi checking Kimi. It is a self-review, not an independent review.
2. The Lean checks ran on Lean 4.33.1 and test small algebra steps. They are not a replay of
   the compact 4.35.0 proof. Kimi says so itself.
3. Kimi reported "32 checked/explained". That merges two grades. The phase 3 prompt asked for
   EXPLAINED, CHECKED and INFERRED counted separately. No report shows the 8-part standard
   (worked numerical example, what breaks without each hypothesis), so the EXPLAINED count
   should be assumed 0 until shown.
4. spine-landau: the Lean itself proves the Landau step ([PolarLandau.lean:88-136](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/Landau/PolarLandau.lean#L88-L136)) and the report
   expands that proof. Its only open item is attribution to a textbook. That is a citation task,
   not a gap in the mathematics. Phase 5 splits the two.

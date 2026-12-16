# Phase 5: summary of what came back (2026-12-15, 9:31 PM)

Source: Kimi K3.1 Pro final report, pasted into chat on 2026-12-16. The 81 delivered files are in
Kimi's workspace (`deliver/phase5/`) and have NOT yet been copied to this machine or checked by us.

> Update, 16 Dec 2026: the delivery is now in [`kimi-deliver/phase5/`](../kimi-deliver/phase5/REPORT.md) and passes
> Kimi's own [`SHA256SUMS`](../kimi-deliver/phase5/SHA256SUMS).

| Item | Kimi's report |
|---|---|
| Grades | 15 EXPLAINED / 21 CHECKED / 9 INFERRED (phase 2: 0 / 28 / 17) |
| Residuals closed | ch3-ribet ([RibetFirstOrder.lean:171-184](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/RibetFirstOrder.lean#L171-L184)); ch2-energy ([Moments.lean:131-182](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L131-L182)); ch3-exchange, all 3 parts ([LowRankIdentity.lean:107-205](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/LowRankIdentity.lean#L107-L205), [RealPair.lean:19-132](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/RealPair.lean#L19-L132), [EqualRankValue.lean:44-87](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/EqualRankValue.lean#L44-L87) and [160-209](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/EqualRankValue.lean#L160-L209)) |
| Newly EXPLAINED | spine-data, spine-volume; spine-star expanded from [New/Main.lean:121-146](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121-L146) |
| Attribution pending | spine-data (Montgomery and Vaughan Cor. 11.19), spine-landau (MV Lemma 15.1) |
| Exchange swarm | 6 agents, 6 accepted; one (m3) first rejected for claiming a norm equals 1 without a source, then corrected |
| Paper / blueprint | 135 pp / 127 pp; built twice; fonts embedded; 59/59 edges; 184 links resolve; chktex unavailable |

## Caveats (our analysis)

1. Self-review only. The m3 rejection shows the internal review does catch errors, but it is
   still one system checking itself.
2. Kimi again says the named docs ([docs/06](../docs/06-what-understanding-means.md), the prompts) were not in its workspace. [docs/06](../docs/06-what-understanding-means.md) was
   never attached, so EXPLAINED is graded against the prompt's summary, not the full standard.
3. The paper went from 30 to 135 pages because whole derivation reports were pasted in. That is a
   record of the work, not yet a readable paper. Editing it is a phase 6 task.
4. Lean checks are small algebra checks on 4.33.1, not a replay of the compact 4.35.0 proof.
5. Other people's expositions (Rubinstein, Banks, Adriazola; see chat of 2026-12-16) have not yet
   been compared with ours.

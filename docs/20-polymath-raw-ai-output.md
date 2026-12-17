# The G.R.H. Polymath raw AI output channel, compared with this repository

Note by Claude Code, 17 December 2026. Source: every message in the channel
[`#raw AI output`](https://rh-polymath.zulipchat.com/#narrow/channel/658819-raw-AI-output) of the G.R.H.
Polymath Zulip, read through Zulip's public web interface (the channel is web-public, so no login and no
browser were needed). ESTABLISHED by count: 19 messages from 25 November to 15 December 2026, 6 authors,
11 attachments. All 11 attachments were downloaded as data and scanned for hidden text and injected
instructions; none was found. No attached code was run. The attachments belong to their authors and are
not copied into this repository.

## What is in the channel

| Date | Author | Topic | What it is | Lean version used |
|---|---|---|---|---|
| 25 Nov | Colin Zwanziger | K-theory bounds | 19-page research note (GPT-6.2 Astra): sharper bounds for torsion in $K$-groups used by the original archive, one exponent from 150 to 2.006; a Lean patch takes it to 16 | Alpöge's original archive |
| 27 Nov | Nihar | Category of theta lifts | 9-page note (Claude): the theta lifts as a category with generators and relations; three relations used by the proof. Later found to be Kudla's seesaw identities | compact edition |
| 3 Dec | Colin Zwanziger | $K$-group bounds | 13-page note (Astra): $\log\lvert K_{4m}(\mathbb Z)\rvert \ll m^4$ by a deformation argument, answering a question of Matt Greenberg | original archive |
| 5 Dec | Hiroyuki Nashida | Integral structure | Survey: how the proof defines integrality of automorphic forms, with file and line references | `grh/` (300k lines) at `72fead10` |
| 6 Dec | Hiroyuki Nashida | Theta lifts | Survey: the two definitions of the theta lift, the seesaw identity, where Siegel-Weil and Rallis are used | `grh/` at `72fead10` |
| 6 Dec | Hiroyuki Nashida, Massimo Frustaci | Windows versus all large $x$ | Survey of why the original proof needs windows $[Y,Y^{3/2}]$, plus a question and answer on how low Hodge-Tate jumps add up in the defect bound | original archive and `grh/`, `grh-compact/` |
| 8 Dec | Manuel Persico | Rubinstein's Appendix A.2 | Calculation (ChatGPT): closed form $g_3(a)=3a+77$ for the exponent of 3 in the worked example | none |
| 8 Dec | Manuel Persico | Theorem B | Proof note and four Lean follow-ups (ChatGPT): a direct selection of ramified forms, uncovered fraction at most $20b^{-4}+2b^{-8}$, checked in Lean and integrated into the community repository and Tau Ceti | Lean 4.36.0 and 4.37.0-rc1 |
| 15 Dec | Manuel Persico | Classical RH in Lean | Specialization of OpenAI's ERH formalization to $\zeta$ alone, built with standard axioms | Lean 4.34.1 |

## How it differs from this repository

ANALYSIS.

| | The channel | This repository |
|---|---|---|
| Unit of work | One narrow question per post | The whole proof, section by section |
| Kind of output | New mathematics (sharper bounds, new Lean lemmas), or a structural survey answering one question | Exposition of the existing proof, audits, a full rebuild, a worklist |
| Edition | Mostly the 300k-line `grh/` or Alpöge's original archive | Only `grh-compact/` |
| Lean | Patches the proof (Persico, Zwanziger) | Does not change the proof; rebuilds it unchanged (docs/17) |
| Evidence style | Declaration names with file and line; "not found" with its search range stated | Lean declarations per step in the section reviews; textbook comparisons |
| Review | "No human expert has reviewed this" stated in each survey | Same: graded by Kimi and Claude, no human referee |

The organizers said on 1 December that another AI-generated writeup of the whole proof now has limited
value. The channel reflects that: nobody there posts a full exposition. Our full readable proof is the
kind of output the community already has several of.

## Where the two meet

ANALYSIS. Four points where our material answers or extends something in the channel:

1. **Nashida's theta-lift survey, section 7,** leaves open whether the Lean statements named after the
   seesaw identity, the Siegel-Weil formula and the Rallis inner product formula agree with the classical
   theorems. That is our class "automorphic and Galois inputs" (sections 8 to 10 of the audits;
   [docs/18](18-after-the-proof.md), Appendix A).
2. **Nashida's windows survey, section 6,** names `exists_prime_modEq_one_log_mem` and
   `IsPolar.exists_window_sub_mul_le`. These are the two Montgomery-Vaughan comparisons in our worklist
   (Corollary 11.19, the Siegel-Walfisz theorem; Lemma 15.1, Landau's theorem).
3. **Persico's Theorem B patches** change constants in the spanning step ("enough forms"). Our audits
   describe the unpatched compact edition; if the community repository adopts the patch, our account of
   that step goes out of date.
4. **Nihar's category note** works from the compact edition as we do. Its Section 7 gives a status for
   each statement, close in spirit to our open-dependency list.

## What is worth posting there

ANALYSIS. Only the parts nobody in the channel has:

- the 59 open dependencies, classified ([`18-open-dependencies.csv`](18-open-dependencies.csv)), as a map
  of where a human write-up is still missing;
- the two textbook comparisons, as a concrete request to anyone with Montgomery and Vaughan;
- a pointer to the full Lean 4.35.0 rebuild ([docs/17](17-certification.md)), stated as a rebuild, not as
  new verification.

The channel's own format is a good model: name the model used, the commit, the edition and what was not
checked, at the top of the post. Outside this channel the project's guidelines require the comment itself
to be written by a person.

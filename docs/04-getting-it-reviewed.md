# Getting the readable proof looked at by a person

Written 2026-12-15. Requirements quoted below were read from the official pages that day.

## What you will be asking for

The Lean proof is Alpöge's (with Claude, 20 Nov 2026), already checked by machine. What a
reviewer can add is a judgement on the human explanation: does the prose say what the Lean says,
and does it explain why it is true. Ask for that, not for "a check of the proof of RH". A small,
specific request (the questions in [`REVIEW-PACKET.md`](../phase2/REVIEW-PACKET.md)) gets answered; a 27-page "please check
this" usually does not.

## Routes, cheapest first

| Step | Route | What it gives you | Condition |
|---|---|---|---|
| 1 | Public preprint on Zenodo (gives a DOI) or in this repo made public | A citable, dated version people can read | Your decision to make it public |
| 2 | Lean community Zulip, and the RH polymath Zulip | Formalization experts can check the informal-to-formal table | Post short, link the PDF and the Lean lines |
| 3 | Direct email to 2 or 3 people who already worked on this proof | The people best placed to judge faithfulness | One short email each, with the review packet attached |
| 4 | arXiv (math.NT, cross-list cs.LO) | Visibility with number theorists | First-time submitters need an endorser |
| 5 | Journal: [Annals of Formalized Mathematics](https://afm.episciences.org/) | Real refereeing (single-blind) | Must be human-authored; see below |

### arXiv
arXiv asks first-time submitters to be endorsed per category. The endorser should know you or
have seen the paper, and endorsement "is not peer review". It is only for authors submitting
their own work. Do not email many endorsers at once.
([arXiv endorsement policy](https://info.arxiv.org/help/endorsement.html))

### [Annals of Formalized Mathematics](https://afm.episciences.org/) (the best-fitting journal)
Aims: papers on the mathematics of formalization, written for mathematicians. The paper must
correspond to a formal artifact, link its main results to specific code, and explain where the
informal and formal statements differ. The manuscript must first be deposited on HAL, arXiv or
Zenodo, then submitted through Episciences. No style file is imposed.
Two points that matter here:
- "Only human-authored manuscripts are accepted", with a disclosure of AI tools and tasks.
  The Kimi draft is a starting point; you must rewrite it in your own words and take
  responsibility for every statement.
- AI-derived insight without a formal artifact is out of scope. Here the artifact exists
  ([grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)), so the paper qualifies only as an exposition tied to that code.
([aims and scope](https://afm.episciences.org/page/aims-and-scope);
[instructions for authors](https://afm.episciences.org/page/instructions-for-authors))

## What to send a reviewer

1. The PDF, one paragraph saying what it is and what it is not ("AI-drafted, Lean-linked, not
   refereed; the Lean proof is Alpöge's").
2. [`REVIEW-PACKET.md`](../phase2/REVIEW-PACKET.md): each open question with its Lean statement and a yes/no question.
3. Links to the pinned commit and the Prove2Me mission.
4. How much time you are asking for (for example "the three questions in Section 9, about an hour").

## Credit

Name Alpöge as the author of the proof everywhere, and the compact edition's maintainer for the
version you link. Your contribution is the readable route and the correspondence table.

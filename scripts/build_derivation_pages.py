"""Regenerate derivations/*.md (one page per step) from Kimi's phase 7 entries file.

Usage: python3 scripts/build_derivation_pages.py

Reads kimi-deliver/phase7/reports/entries.json. For each of the 45 entries it rewrites the
page derivations/<no>-<label>.md: header table, statement, derivation, Kimi's check notes,
attribution note, and links to every full report found in kimi-deliver/ and kimi-work/.
Kimi's text is copied unchanged, except that \\operatorname is written \\mathrm so that
GitHub can render it (scripts/gh_math.py). Reviewer notes from this repository are kept separate and
marked as such. Then it rewrites the index derivations/README.md.
"""
import json
import re
from pathlib import Path

from gh_math import github_math

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "derivations"
ENTRIES = ROOT / "kimi-deliver/phase7/reports/entries.json"
LEAN_BASE = ("https://github.com/lsernau/grh-lean/blob/"
             "72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/")
CHECK_DATE = "16 Dec 2026"

# Findings from this repository's own review, shown on the page in a separate section.
REVIEWER_NOTES = {
    "spine-rh": (
        "**Statement mismatch (found 16 Dec 2026).** Kimi states this step as the critical-strip "
        "claim (0 < Re s < 1). In the pinned source the type `RiemannZetaZerosOnLine` "
        "([`src/Statements.lean:3-4`](" + LEAN_BASE + "src/Statements.lean#L3-L4)) is the full "
        "statement: every zero s of zeta with s not a trivial zero and s not equal to 1 has "
        "Re s = 1/2. That is the same shape as Mathlib's `RiemannHypothesis`, and the theorem is "
        "proved by `:= riemannHypothesis` ([`src/Main.lean:6`](" + LEAN_BASE + "src/Main.lean#L6)). "
        "The Lean result is stronger than the prose says, so nothing is lost mathematically, but "
        "the EXPLAINED grade rests on a misstated declaration and should be corrected."
    ),
}


def lean_link(decl, loc):
    file, _, line = loc.partition(":")
    url = f"{LEAN_BASE}{file}#L{line}"
    return f"[`{decl}`]({url}) in [`{loc}`]({url})"


def existing_pages():
    pages = {}
    for path in PAGES.glob("[0-9]*.md"):
        number, label = path.stem.split("-", 1)
        pages[label] = (number, path)
    return pages


def old_section(text, heading):
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |^---$)", text, re.S | re.M)
    return match.group(1).strip() if match else ""


def node_line(text):
    match = re.search(r"^\| Prove2Me node \| (.*) \|$", text, re.M)
    return match.group(1) if match else "none"


def report_links(label, old_text):
    links = [line for line in old_section(old_text, "Full report").splitlines() if line.strip()]
    for kind in ("report", "attempts"):
        path = ROOT / f"kimi-deliver/phase7/promotions/{label}.{kind}.md"
        if path.exists():
            rel = path.relative_to(ROOT).as_posix()
            links.append(f"- Phase 7 promotion {kind}: [`{path.name}`](../{rel})")
    path = ROOT / f"kimi-deliver/phase7/reports/{label}.report.md"
    if path.exists():
        links.append(f"- Phase 7 report: [`{path.name}`](../{path.relative_to(ROOT).as_posix()})")
    return links


def render(number, entry, old_text):
    label = entry["label"]
    parts = [
        f"# {number} {entry['title']}",
        "",
        "| | |",
        "|---|---|",
        f"| Label | `{label}` |",
        f"| Grade (Kimi, phase 7) | **{entry['explanation_status']}** |",
        f"| Lean | {lean_link(entry['lean'], entry['loc'])} |",
        f"| Prove2Me node | {node_line(old_text)} |",
        f"| Attribution | {entry['attribution']} |",
        f"| Location check | Declaration found at the given line of the pinned source "
        f"([`check_entries.py`](../scripts/check_entries.py), {CHECK_DATE}) |",
        "",
        "## Statement", "", entry["statement"].strip(), "",
        "## Derivation", "", str(entry["proof"]).strip(), "",
    ]
    links = report_links(label, old_text)
    if links:
        parts += ["## Full report", "", *links, ""]
    parts += ["## Kimi's check notes", "", str(entry["faithfulness"]).strip(), "",
              "## Attribution note", "", (entry.get("attribution_note") or "_none_").strip(), ""]
    if label in REVIEWER_NOTES:
        parts += ["## Reviewer note (this repository, not Kimi)", "", REVIEWER_NOTES[label], ""]
    parts += ["---", "",
              "Source: Kimi K3.1 Pro (Open Math), phase 7, [`entries.json`]"
              "(../kimi-deliver/phase7/reports/entries.json), copied unchanged into this page"
              " (only `\\operatorname` is written `\\mathrm`, so that GitHub can render it) "
              f"on {CHECK_DATE}. Self-review only; not refereed. Back to "
              "[the index](README.md) or [the 45 steps](../docs/11-the-45-steps.md).", ""]
    return "\n".join(parts)


def sort_key(number):
    chapter, step = number.split(".")
    return int(chapter), int(step)


def main():
    entries = json.loads(ENTRIES.read_text())
    pages = existing_pages()
    rows = []
    for entry in entries:
        number, path = pages[entry["label"]]
        old_text = path.read_text()
        path.write_text(github_math(render(number, entry, old_text)))
        words = len(str(entry["proof"]).split())
        has_report = "yes" if report_links(entry["label"], old_text) else ""
        rows.append((number, entry, words, has_report))
    rows.sort(key=lambda row: sort_key(row[0]))
    counts = {g: sum(r[1]["explanation_status"] == g for r in rows)
              for g in ("EXPLAINED", "CHECKED", "INFERRED")}
    lines = [
        "# Derivations of the 45 steps",
        "",
        "One page per step, generated by [`build_derivation_pages.py`](../scripts/build_derivation_pages.py) "
        "from Kimi's phase 7 entries file "
        "([`entries.json`](../kimi-deliver/phase7/reports/entries.json)). Kimi's text is copied "
        "unchanged (only `\\operatorname` is written `\\mathrm`, so that GitHub can render it); this repository's own findings appear only under a separately headed reviewer "
        "note. Grades are Kimi's self-review and are not refereed.",
        "",
        f"Grades: **{counts['EXPLAINED']} EXPLAINED / {counts['CHECKED']} CHECKED / "
        f"{counts['INFERRED']} INFERRED**. \"Words\" counts the derivation field only, split on spaces.",
        "",
        "| No. | Label | Step | Grade | Words | Full report |",
        "|---|---|---|---|---:|---|",
    ]
    for number, entry, words, has_report in rows:
        file = f"{number}-{entry['label']}.md"
        lines.append(f"| {number} | `{entry['label']}` | [{entry['title']}]({file}) | "
                     f"{entry['explanation_status']} | {words:,} | {has_report} |")
    (PAGES / "README.md").write_text("\n".join(lines) + "\n")
    print(f"pages: {len(rows)}; grades: {counts}")


if __name__ == "__main__":
    main()

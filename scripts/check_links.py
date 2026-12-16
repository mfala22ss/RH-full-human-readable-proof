"""Check links in this repository's own Markdown files.

Usage: python3 scripts/check_links.py

Covers README.md, docs/, derivations/, data/*.md and the phase 4 to 6 summaries: the files this
project wrote. Left as delivered or as sent: Kimi's reports (phase1/, phase2/, kimi-deliver/,
kimi-work/), the prompts in kimi/ and the chat exports.
Reports (1) relative links whose target does not exist, including #anchors in Markdown targets,
and (2) code spans that name an existing repository file but are not inside a link.
Exits 1 if anything is reported.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCOPE = ["README.md", "docs/*.md", "derivations/*.md", "data/*.md", "playbook/*.md",
         "phase4/*.md", "phase5/*.md", "phase6/*.md"]
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
CODE = re.compile(r"`([^`\s]+)`")


def slug(heading):
    text = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return text.replace(" ", "-")


def anchors(path):
    return {slug(m.group(1)) for m in re.finditer(r"^#+ (.*)$", path.read_text(), re.M)}


def strip_links(line):
    return LINK.sub("", line)


def main():
    files = sorted({p for pattern in SCOPE for p in ROOT.glob(pattern)})
    broken, unlinked = [], []
    for path in files:
        for n, line in enumerate(path.read_text().splitlines(), 1):
            for _, target in LINK.findall(line):
                if re.match(r"^(https?|mailto):", target):
                    continue
                file_part, _, anchor = target.partition("#")
                dest = (path.parent / file_part).resolve() if file_part else path
                if not dest.exists():
                    broken.append(f"{path.relative_to(ROOT)}:{n}: {target}")
                elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                    broken.append(f"{path.relative_to(ROOT)}:{n}: missing anchor {target}")
            for span in CODE.findall(strip_links(line)):
                candidate = span.split(":")[0]
                if "/" in candidate and ((path.parent / candidate).exists() or (ROOT / candidate).exists()):
                    unlinked.append(f"{path.relative_to(ROOT)}:{n}: `{span}`")
    for item in broken:
        print("BROKEN  ", item)
    for item in unlinked:
        print("UNLINKED", item)
    print(f"files: {len(files)}; broken: {len(broken)}; unlinked file paths: {len(unlinked)}")
    sys.exit(1 if broken or unlinked else 0)


if __name__ == "__main__":
    main()

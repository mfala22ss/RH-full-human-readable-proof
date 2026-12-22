"""Check that the maths in this repository's own Markdown files will render on GitHub.

Usage: python3 scripts/check_math.py

Same scope as check_links.py: the files this project wrote. Kimi's deliveries, the prompts in
kimi/ and the chat exports are left as delivered.
GitHub's math renderer refuses some LaTeX macros and then shows the raw source with the error
"The following macros are not allowed". This reports every such macro outside code spans.
Exits 1 if anything is reported.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCOPE = ["README.md", "docs/*.md", "derivations/*.md", "data/*.md", "playbook/*.md",
         "phase4/*.md", "phase5/*.md", "phase6/*.md"]
# Macros GitHub refuses. \operatorname was seen failing on the README on 22 Dec 2026.
REFUSED = re.compile(r"\\(operatorname)\b")
FENCE = re.compile(r"```.*?```", re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")


def problems(text):
    text = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    text = INLINE_CODE.sub("", text)
    for no, line in enumerate(text.splitlines(), 1):
        for m in REFUSED.finditer(line):
            yield no, m.group(1)


def main():
    found = 0
    for pattern in SCOPE:
        for path in sorted(ROOT.glob(pattern)):
            for no, macro in problems(path.read_text(encoding="utf-8")):
                print(f"{path.relative_to(ROOT)}:{no}: \\{macro} is not allowed on GitHub")
                found += 1
    print(f"{found} refused macro(s)" if found else "math macros ok")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

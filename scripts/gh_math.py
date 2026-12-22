"""Rewrite LaTeX that GitHub's math renderer refuses into an equivalent it accepts.

Usage: python3 scripts/gh_math.py FILE...   (rewrites the files in place)
Also imported by build_derivation_pages.py.

GitHub refuses \\operatorname ("The following macros are not allowed: operatorname") and then
shows the raw source. \\operatorname{X} is written \\mathrm{X}, the same upright name; a thin
space \\, is added where a letter, digit or symbol macro follows directly, to keep the operator
spacing. Code spans and fenced code are left alone.
"""
import re
import sys
from pathlib import Path

OPNAME = re.compile(r"\\operatorname\s*\{([^{}]*)\}(?=[ \t]*(\\[A-Za-z]+|[A-Za-z0-9])?)")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
NO_SPACE_BEFORE = {"\\left", "\\right", "\\,", "\\;", "\\quad", "\\qquad", "\\big", "\\Big",
                   "\\bigl", "\\bigr", "\\Bigl", "\\Bigr"}


def _name(m):
    nxt = m.group(2)
    space = "\\," if nxt and nxt not in NO_SPACE_BEFORE else ""
    return f"\\mathrm{{{m.group(1)}}}{space}"


def github_math(text):
    out, pos = [], 0
    for m in CODE.finditer(text):
        out.append(OPNAME.sub(_name, text[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(OPNAME.sub(_name, text[pos:]))
    return "".join(out)


def main(paths):
    for p in map(Path, paths):
        old = p.read_text(encoding="utf-8")
        new = github_math(old)
        if new != old:
            p.write_text(new, encoding="utf-8")
            print(f"rewrote {p}")


if __name__ == "__main__":
    main(sys.argv[1:])

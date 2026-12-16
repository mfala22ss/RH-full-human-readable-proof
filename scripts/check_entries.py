"""Check Kimi's 45 step entries against the pinned compact Lean source.

Usage: python3 scripts/check_entries.py ENTRIES_JSON GRH_COMPACT_DIR > report.md

For each entry it checks (1) the declaration named in `lean` is declared at the file and
line given in `loc`, and (2) every backticked Lean-style name in the entry's text is declared
somewhere in the source or the pinned Mathlib. It checks location and names only, not meaning.
"""
import json
import re
import sys
from pathlib import Path

DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*"
                  r"(?:theorem|lemma|def|abbrev|structure|class|instance|inductive)\s+([^\s:({\[]+)")
TICK = re.compile(r"`([A-Za-z_][A-Za-z0-9_.']*)`")
NOT_NAMES = {"sorry", "admit", "native_decide", "grind", "simp", "calc", "linarith", "ring",
             "field", "grw", "maT", "def_h", "both", "crude", "index", "pole", "induced"}


def declared_names(root):
    names, where = set(), {}
    for path in root.rglob("*.lean"):
        rel = path.relative_to(root).as_posix()
        for n, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
            m = DECL.match(line)
            if m:
                full = m.group(1)
                names.add(full)
                names.add(full.split(".")[-1])
                where.setdefault(full, []).append((rel, n))
    return names, where


def main():
    entries = json.load(open(sys.argv[1]))
    src = Path(sys.argv[2])
    names, where = declared_names(src / "src")
    mathlib = src / ".lake/packages/mathlib/Mathlib"
    ml_names, _ = declared_names(mathlib) if mathlib.exists() else (set(), {})
    print("| Label | Declaration | Given location | Found at given line | Unresolved names in text |")
    print("|---|---|---|---|---|")
    bad_loc = bad_names = 0
    for e in entries:
        decl, loc = e["lean"], e["loc"]
        file, _, line = loc.partition(":")
        file = file.removeprefix("src/")
        hits = [w for k, ws in where.items() if k == decl or k.endswith("." + decl) or decl.endswith("." + k) for w in ws]
        ok = any(f == file and abs(n - int(line or 0)) <= 3 for f, n in hits)
        bad_loc += not ok
        text = " ".join(str(e.get(k, "")) for k in ("statement", "proof", "faithfulness"))
        unresolved = sorted({t for t in TICK.findall(text)
                             if "." in t or "_" in t
                             if t not in NOT_NAMES and t.split(".")[-1] not in names | ml_names
                             and t not in names | ml_names and not t.endswith((".lean", ".md", ".json"))})
        bad_names += bool(unresolved)
        found = "yes" if ok else "NO: " + ", ".join(f"{f}:{n}" for f, n in hits[:3])
        print(f"| `{e['label']}` | `{decl}` | `{loc}` | {found} | {', '.join(unresolved) or 'none'} |")
    print(f"\nEntries: {len(entries)}. Location mismatches: {bad_loc}. Entries with unresolved names: {bad_names}.")


if __name__ == "__main__":
    main()

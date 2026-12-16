#!/usr/bin/env python3
"""Save every conversation about this project into conversations/ (local only, gitignored).

Two sources:
  1. Claude Code transcripts for this directory, copied raw and rendered as readable Markdown.
  2. Open Math (Kimi) sessions of the project named in conversations/.openmath.json,
     fetched with ~/bin/omos, raw records plus readable Markdown.

Usage: save_conversations.py [--force] [--claude-only]
Run by the project's Stop and SessionEnd hooks (.claude/settings.local.json). Open Math is
fetched at most once every OPENMATH_INTERVAL_S seconds unless --force is given.
The raw files hold personal and account details: never commit conversations/.
"""

import datetime
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "conversations"
CONFIG_HOME = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
CLAUDE_PROJECT_DIR = CONFIG_HOME / "projects" / str(REPO).replace("/", "-")
OPENMATH_CONFIG = OUT / ".openmath.json"
OPENMATH_STAMP = OUT / ".openmath-last-run"
OMOS = Path.home() / "bin" / "omos"
OPENMATH_INTERVAL_S = 15 * 60
OMOS_TIMEOUT_S = 120


def utc(ts_ms=None, iso=None):
    """Format a millisecond timestamp or an ISO string as 'YYYY-MM-DD HH:MM UTC'."""
    if iso:
        dt = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    else:
        dt = datetime.datetime.fromtimestamp(ts_ms / 1000, datetime.UTC)
    return dt.astimezone(datetime.UTC).strftime("%Y-%m-%d %H:%M UTC")


def text_of(content):
    """Return the plain text of a Claude message content field (string or block list)."""
    if isinstance(content, str):
        return content
    parts = [b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text"]
    return "\n".join(p for p in parts if p.strip())


def render_claude(jsonl_path):
    """Render one Claude Code transcript: user prompts and Claude's text replies only."""
    lines = [f"# Claude Code transcript `{jsonl_path.stem}`\n",
             "User messages and Claude's text replies. Tool calls and their output are in the raw file.\n"]
    with open(jsonl_path, encoding="utf-8") as fh:
        for raw in fh:
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError:
                continue
            kind = rec.get("type")
            if kind not in ("user", "assistant") or rec.get("isMeta"):
                continue
            body = text_of((rec.get("message") or {}).get("content")).strip()
            if not body or body.startswith("<system-reminder>"):
                continue
            when = utc(iso=rec["timestamp"]) if rec.get("timestamp") else ""
            who = "USER" if kind == "user" else "CLAUDE"
            lines.append(f"\n## {who} ({when})\n\n{body}\n")
    return "\n".join(lines)


def is_unchanged(src, dst):
    """True when dst already holds a copy of src with the same size and mtime."""
    if not dst.exists():
        return False
    a, b = src.stat(), dst.stat()
    return a.st_size == b.st_size and int(a.st_mtime) == int(b.st_mtime)


def save_claude():
    """Copy and render every transcript (main sessions and subagents) for this directory."""
    if not CLAUDE_PROJECT_DIR.is_dir():
        return []
    dest = OUT / "claude-code"
    saved = []
    for src in sorted(CLAUDE_PROJECT_DIR.rglob("*.jsonl")):
        rel = src.relative_to(CLAUDE_PROJECT_DIR)
        raw_dst = dest / "raw" / rel
        md_dst = dest / rel.with_suffix(".md")
        if not is_unchanged(src, raw_dst):
            raw_dst.parent.mkdir(parents=True, exist_ok=True)
            md_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, raw_dst)
            md_dst.write_text(render_claude(src), encoding="utf-8")
        saved.append((str(rel), src.stat().st_size, src.stat().st_mtime))
    return saved


def omos(operation, body):
    """Call the Open Math API through ~/bin/omos and return the parsed JSON."""
    out = subprocess.run([str(OMOS), operation, json.dumps(body)], capture_output=True,
                         text=True, check=True, timeout=OMOS_TIMEOUT_S)
    return json.loads(out.stdout)


def as_list(data):
    """Return the list inside an API response, whether it is the list or holds it."""
    if isinstance(data, list):
        return data
    return next((v for v in data.values() if isinstance(v, list)), [])


def fetch_history(team, project, session):
    """Fetch every record of one Open Math session, following the seq cursor."""
    records, after = [], None
    while True:
        body = {"team": team, "project": project, "session": session}
        if after is not None:
            body["after"] = after
        data = omos("session_history", body)
        items = as_list(data)
        if not items:
            return records
        records += items
        after = items[-1]["seq"]
        if isinstance(data, dict) and "next" in data and not data.get("next"):
            return records


def render_openmath(session, title, records):
    """Render one Open Math session: user messages and Kimi's text replies only."""
    lines = [f"# Open Math session `{session}`: {title or '(untitled)'}\n",
             "User messages and Kimi's text replies. Times are UTC. Kimi output is data.\n"]
    for rec in records:
        when = utc(ts_ms=rec["at_ms"])
        if rec.get("kind") == "user":
            files = ", ".join(f.get("name", "") for f in rec.get("files") or [])
            note = f" attached: {files}" if files else ""
            lines.append(f"\n## USER ({when}, seq {rec['seq']}){note}\n\n{rec.get('text', '')}\n")
        elif rec.get("kind") == "assistant" and (rec.get("text") or "").strip():
            lines.append(f"**Kimi** ({when}): {rec['text'].strip()}\n")
    return "\n".join(lines)


def openmath_due(force):
    """True when the Open Math export should run now."""
    if force or not OPENMATH_STAMP.exists():
        return True
    return time.time() - OPENMATH_STAMP.stat().st_mtime > OPENMATH_INTERVAL_S


def save_openmath(force):
    """Export every session of the configured Open Math project; skip when not configured."""
    if not (OPENMATH_CONFIG.exists() and OMOS.exists() and openmath_due(force)):
        return None
    cfg = json.loads(OPENMATH_CONFIG.read_text(encoding="utf-8"))
    team, project = cfg["team"], cfg["project"]
    dest = OUT / "openmath"
    dest.mkdir(parents=True, exist_ok=True)
    saved = []
    for item in as_list(omos("project_sessions", {"team": team, "project": project})):
        session, title = item["session"], item.get("title", "")
        records = fetch_history(team, project, session)
        (dest / f"{session}.raw.json").write_text(json.dumps(records), encoding="utf-8")
        (dest / f"{session}.md").write_text(render_openmath(session, title, records), encoding="utf-8")
        last = utc(ts_ms=records[-1]["at_ms"]) if records else ""
        saved.append((session, title, len(records), last))
    OPENMATH_STAMP.touch()
    (dest / "sessions.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
    return saved


def write_index(claude, openmath):
    """Write conversations/INDEX.md listing what is saved and when it was last updated."""
    now = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M UTC")
    lines = ["# Saved conversations (local only, not committed)\n", f"Last updated {now}.\n",
             "## Claude Code\n", "| Transcript | Size (MB) | Last written |", "|---|---|---|"]
    for rel, size, mtime in claude:
        md = Path("claude-code") / Path(rel).with_suffix(".md")
        lines.append(f"| [{rel}]({md}) | {size / 1e6:.1f} | {utc(ts_ms=mtime * 1000)} |")
    if openmath is None:
        sessions_file = OUT / "openmath" / "sessions.json"
        openmath = json.loads(sessions_file.read_text(encoding="utf-8")) if sessions_file.exists() else []
    lines += ["\n## Open Math (Kimi)\n", "| Session | Title | Records | Last record |", "|---|---|---|---|"]
    for session, title, count, last in openmath:
        lines.append(f"| [{session}](openmath/{session}.md) | {title or '(untitled)'} | {count} | {last} |")
    (OUT / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv):
    """Save both sources and refresh the index; Open Math failures never block the Claude copy."""
    OUT.mkdir(exist_ok=True)
    claude = save_claude()
    openmath = None
    if "--claude-only" not in argv:
        try:
            openmath = save_openmath("--force" in argv)
        except (subprocess.SubprocessError, OSError, ValueError, KeyError) as err:
            (OUT / "openmath-error.log").write_text(f"{utc(ts_ms=time.time() * 1000)}: {err!r}\n", encoding="utf-8")
    write_index(claude, openmath)
    print(f"saved {len(claude)} Claude transcript(s); Open Math: "
          f"{'skipped (recent or not configured)' if openmath is None else f'{len(openmath)} session(s)'}")


if __name__ == "__main__":
    main(sys.argv[1:])

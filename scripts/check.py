#!/usr/bin/env python3
"""Keep the plugin copies in sync and scan the repo for private leaks.

    python3 scripts/check.py          # verify: plugin copies + leak scan
    python3 scripts/check.py --sync   # copy literary/<name>/agent.md into the plugin, then verify

The source of truth is literary/<name>/agent.md. The plugin needs its own
copy at plugins/literary-crew/agents/<name>.md; --sync rewrites those
copies (and removes copies whose agent is gone), it never touches the
sources.

The leak scan reads three guard files that live OUTSIDE this repo, so the
repo never lists what it protects:
    ~/.claude/the-crew-private-names.txt   one name per line
    ~/.claude/the-crew-house-patterns.txt  label<TAB>python-regex per line
    ~/.claude/the-crew-placeholders.txt    [agent] sections, old==>new lines;
                                           every "old" string is forbidden here
A missing or empty guard file is a refusal (exit 2), not a pass. Any hit is
exit 1. Hits print file:line and a label, never the matched text.
"""
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SOURCES = REPO / "literary"
PLUGIN_AGENTS = REPO / "plugins" / "literary-crew" / "agents"
GUARD_DIR = Path.home() / ".claude"
PRIVATE_NAMES = GUARD_DIR / "the-crew-private-names.txt"
HOUSE_PATTERNS = GUARD_DIR / "the-crew-house-patterns.txt"
PLACEHOLDERS = GUARD_DIR / "the-crew-placeholders.txt"

# Generic shapes, mirrored from the-crew's scripts/build.py. The character
# classes keep this file from matching its own rules.
STATIC_PATTERNS = [
    ("memory-tool call", re.compile(r"min[d]_[a-z_]+\(")),
    ("house companion name", re.compile(r"\bR[o]ok\b")),
    ("owner first name", re.compile(r"\bF[a]lco\b")),
    ("local home path", re.compile(r"/User[s]/(?!YOU/)")),
    ("remote shell target", re.compile(r"ss[h] (?!<host>)")),
    ("private craft reference", re.compile(r"craft[-]dna|[Cc]raft D[N]A")),
    ("house skills path", re.compile(r"skills/writing[-]protocol")),
]

# The copyright holder may appear in these two files only, taken from the
# NOTICE line "Copyright <year> <holder> (The Funkatorium)".
HOLDER_FILES = {"LICENSE", "NOTICE"}
HOLDER_LINE = re.compile(r"Copyright \d{4} (.+?) \(The Funkatorium\)")

SKIP_DIRS = {".git", "__pycache__"}


def read_lines(path):
    if not path.exists():
        return []
    out = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.strip().startswith("#"):
            out.append(raw)
    return out


def load_guards():
    names = [line.split("#", 1)[0].strip() for line in read_lines(PRIVATE_NAMES)]
    names = [n for n in names if n]

    house = []
    for line in read_lines(HOUSE_PATTERNS):
        parts = line.split("#", 1)[0].split("\t", 1)
        if len(parts) == 2 and parts[0].strip() and parts[1].strip():
            house.append((parts[0].strip(), re.compile(parts[1].strip())))

    literals = []
    for line in read_lines(PLACEHOLDERS):
        if line.strip().startswith("[") or "==>" not in line:
            continue
        old = line.split("==>", 1)[0]
        if old.strip():
            literals.append(old)

    missing = [p.name for p, got in ((PRIVATE_NAMES, names), (HOUSE_PATTERNS, house), (PLACEHOLDERS, literals)) if not got]
    if missing:
        print("REFUSED: guard file missing or empty: " + ", ".join(missing), file=sys.stderr)
        sys.exit(2)

    patterns = list(STATIC_PATTERNS) + house
    patterns.append(("private name", re.compile(r"\b(" + "|".join(re.escape(n) for n in names) + r")\b")))
    patterns += [("house placeholder source", re.compile(re.escape(s))) for s in literals]
    return patterns


def copyright_holder():
    notice = REPO / "NOTICE"
    match = HOLDER_LINE.search(notice.read_text(encoding="utf-8")) if notice.exists() else None
    return match.group(1) if match else None


def repo_files():
    for path in sorted(REPO.rglob("*")):
        if path.is_file() and not SKIP_DIRS.intersection(path.relative_to(REPO).parts):
            yield path


def leak_scan(patterns):
    holder = copyright_holder()
    hits = []
    for path in repo_files():
        rel = path.relative_to(REPO).as_posix()
        # Binary files (portraits) are scanned too: metadata can carry paths.
        text = path.read_bytes().decode("utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            if holder and rel in HOLDER_FILES:
                line = line.replace(holder, "")
            for label, pattern in patterns:
                if pattern.search(line):
                    hits.append(f"{rel}:{lineno}: {label}")
    return hits


def source_names():
    return sorted(d.name for d in SOURCES.iterdir() if (d / "agent.md").is_file())


def sync():
    PLUGIN_AGENTS.mkdir(parents=True, exist_ok=True)
    wanted = set(source_names())
    for name in wanted:
        shutil.copyfile(SOURCES / name / "agent.md", PLUGIN_AGENTS / f"{name}.md")
    for stale in PLUGIN_AGENTS.glob("*.md"):
        if stale.stem not in wanted:
            stale.unlink()
            print(f"removed stale plugin copy: {stale.name}")


def plugin_drift():
    problems = []
    wanted = set(source_names())
    have = {p.stem for p in PLUGIN_AGENTS.glob("*.md")} if PLUGIN_AGENTS.exists() else set()
    for name in sorted(wanted - have):
        problems.append(f"missing plugin copy: {name}")
    for name in sorted(have - wanted):
        problems.append(f"plugin copy without a source: {name}")
    for name in sorted(wanted & have):
        if (SOURCES / name / "agent.md").read_bytes() != (PLUGIN_AGENTS / f"{name}.md").read_bytes():
            problems.append(f"plugin copy differs from source: {name} (run --sync)")
    return problems


def main(argv):
    if argv not in ([], ["--sync"]):
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        print("usage: check.py [--sync]", file=sys.stderr)
        return 2
    patterns = load_guards()
    if argv == ["--sync"]:
        sync()

    problems = plugin_drift()
    hits = leak_scan(patterns)
    for line in problems:
        print(f"DRIFT {line}")
    for line in hits:
        print(f"BLOCKED {line}")
    if problems or hits:
        return 1
    print(f"ok: {len(source_names())} agents, plugin copies in sync, no leak hits")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

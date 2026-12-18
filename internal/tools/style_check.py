#!/usr/bin/env python3
"""Heuristic style checker for the Book of Contsu.

Flags the patterns listed in internal/writing-style.md. It is noisy on purpose:
a hit means "look at this line", not "this line is wrong".

Usage (from the repo root):
    python3 internal/tools/style_check.py              # all reader-facing pages
    python3 internal/tools/style_check.py stories/     # one folder or file
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SKIP_DIRS = {".git", "internal", "_site"}

PATTERNS = {
    "antithesis": [
        r"\bnot because\b",
        r"\bnot [^.;\n]{2,40}, but\b",
        r"\b(?:is|was|are|were|isn't|wasn't|aren't|weren't|is not|was not) not? [^.\n]{2,50}[,;—] (?:it|they|he|she)(?:'s| is| was| are)\b",
        r"\b[Ii]t (?:never|doesn't|does not) [^.\n]{2,40}\. (?:It|He|She|They) (?:only|just|simply)\b",
        r"\bnot [^.\n]{2,40}\. (?:It|He|She|They|Just) [a-z]",
    ],
    "intensifier": [
        r"\bnever once\b", r"\bonly ever\b", r"\bsimply\b", r"\bfinally\b",
        r"\ball at once\b", r"\btruly\b", r"\bgenuinely\b",
    ],
    "jargon": [
        r"calcif", r"load-bearing", r"operationaliz", r"highest-leverage",
        r"cross-domain", r"\blegible\b", r"\bmapped to\b", r"\bmechanism\b",
        r"\bcosmology\b", r"\bsynthesi[sz]",
    ],
    "design-voice": [
        r"\bPhase \d", r"\*Confirmed", r"\bPlaceholder\b", r"to be drafted",
        r"\bsoften the\b", r"\bOpen Decisions\b", r"\bthe plan\b", r"\bdeliberate redundancy\b",
        r"\bdeliberately\b",
    ],
    "explains-itself": [
        r"\bthat's the point\b", r"\bthe point (?:was|is|isn't)\b",
        r"\bwhat (?:this|it) means\b", r"\bthe whole point\b",
    ],
}

WORD = re.compile(r"[A-Za-z']+")


def pages(targets):
    if not targets:
        targets = ["."]
    for t in targets:
        p = os.path.join(ROOT, t)
        if os.path.isfile(p):
            yield p
            continue
        for dirpath, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in sorted(files):
                if f.endswith(".md"):
                    yield os.path.join(dirpath, f)


def body(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:]
    return text


def check(path):
    raw = open(path, encoding="utf-8").read()
    text = body(raw)
    words = len(WORD.findall(text))
    dashes = text.count("—")
    per100 = (dashes / words * 100) if words else 0
    hits = {}
    lines = text.splitlines()
    for cat, pats in PATTERNS.items():
        for pat in pats:
            rx = re.compile(pat)
            for i, line in enumerate(lines, 1):
                for m in rx.finditer(line):
                    hits.setdefault(cat, []).append((i, m.group(0)))
    closing_note = bool(re.search(r"\n---\s*\n\s*\*[^\n]{40,}\*\s*$", text))
    return words, dashes, per100, hits, closing_note


def main():
    rel = lambda p: os.path.relpath(p, ROOT)
    rows = []
    for path in pages(sys.argv[1:]):
        if os.path.basename(path) == "README.md":
            continue
        words, dashes, per100, hits, note = check(path)
        total = sum(len(v) for v in hits.values())
        rows.append((rel(path), words, dashes, per100, total, note, hits))

    print(f"{'page':44} {'words':>6} {'dash/100w':>9} {'hits':>5}  closing-note")
    for r in rows:
        print(f"{r[0]:44} {r[1]:6d} {r[3]:9.1f} {r[4]:5d}  {'YES' if r[5] else ''}")
    print()
    for r in rows:
        if not r[6]:
            continue
        print(f"== {r[0]}")
        for cat, items in sorted(r[6].items()):
            shown = "; ".join(f"L{ln} \"{t}\"" for ln, t in items[:6])
            more = f" (+{len(items) - 6} more)" if len(items) > 6 else ""
            print(f"   {cat:16} {len(items):3d}  {shown}{more}")


if __name__ == "__main__":
    main()

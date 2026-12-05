#!/usr/bin/env python3
"""Checks that every story Gemini found is really in the client's transcripts.

    .venv/Scripts/python tools/check_quotes.py videos/X/02-stories.md

For each `## story` in the file, the `- Quote:` must appear word for word in its `- Source file:`
(ignoring case, punctuation and line breaks; `...` may skip words, as long as the parts appear in
order). The tool adds a `- Quote check:` line under each quote and prints a summary. Only stories
marked OK may go into client/stories.md.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_GAP = 1500   # characters a "..." may skip (about 250 words)


def norm(text: str) -> str:
    return " ".join(re.sub(r"[^\w]+", " ", text.lower()).split())


def found_in_order(quote: str, transcript: str) -> bool:
    parts = [norm(p) for p in re.split(r"\.\.\.|…", quote)]
    parts = [p for p in parts if p]
    if not parts or sum(len(p.split()) for p in parts) < 8:
        return False                       # too short to prove anything
    transcript = f" {transcript} "        # whole words only: "thro" must not match "throwing"
    start = transcript.find(f" {parts[0]} ")
    while start != -1:                    # try every place the first part occurs
        pos, ok = start + len(parts[0]) + 1, True
        for part in parts[1:]:            # each "..." may skip at most MAX_GAP characters: one passage, not two
            i = transcript.find(f" {part} ", pos)
            if i == -1 or i - pos > MAX_GAP:
                ok = False
                break
            pos = i + len(part) + 1
        if ok:
            return True
        start = transcript.find(f" {parts[0]} ", start + 1)
    return False


def transcript_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    return text.split("\n---\n", 1)[1] if "\n---\n" in text else text   # skip the header


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    path = path if path.is_absolute() else ROOT / path
    lines = path.read_text(encoding="utf-8").splitlines()
    lines = [l for l in lines if not l.startswith("- Quote check:")]   # re-runs start clean

    out, results, source, name = [], [], None, None
    for line in lines:
        out.append(line)
        if line.startswith("## "):
            name, source = line[3:].strip(), None
        elif line.startswith("- Source file:"):
            source = line.split(":", 1)[1].strip().strip("`")
        elif line.startswith("- Quote:") and name:
            quote = line.split(":", 1)[1].strip().strip('"“”')
            src = (ROOT / source) if source else None
            if not src or not src.is_file():
                verdict = f"FAILED, source file not found ({source})"
            elif found_in_order(quote, norm(transcript_body(src))):
                verdict = f"OK, found word for word in {source}"
            else:
                verdict = f"FAILED, quote not found in {source}"
            out.append(f"- Quote check: {verdict}")
            results.append((name, verdict.startswith("OK")))

    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    ok = sum(1 for _, good in results if good)
    print(f"{ok} of {len(results)} stories passed the quote check.")
    for story, good in results:
        print(f"  {'OK    ' if good else 'FAILED'} {story}")


if __name__ == "__main__":
    main()

---
name: revise
description: Step 7 of the script pipeline. Claude applies the critique, then rewrites the whole draft cold and cuts about 10%, writing 07-final.md plus a pre-recording checklist. Use when the user runs /revise or asks to apply the feedback.
argument-hint: <video folder>
---

# /revise: the final script

Read `05-draft.md`, `06-critique.md` and the same context as `/draft`: `rules/anti-ai.md`, `rules/craft.md`, `rules/youtube-structure.md`, `client/voice.md`, `client/examples/`, `client/lessons.md`, `client/stories.md`, `03-outline.md` and `04-sources.md`.

This step is a rewrite, not a patch. The critique lists at most five issues; fixing only those leaves every other line exactly as the first draft wrote it. So there are two passes.

## Pass 1: the critique

Go through every issue in the critique. Fix it, or decline it with a one-line reason, for example: "the client says this in examples/03", or "the fix needs a fact we don't have, so it's now a bracket". Problems from the fact and story check are never declined: fix the line or turn it into a `[bracket]`.

## Pass 2: the cold rewrite

Now read the whole script top to bottom as the viewer would hear it, at the client's pace, as if someone else wrote it. Then rewrite it end to end:

1. **The biggest attention problem first** (`rules/youtube-structure.md`, revision diagnostics; `rules/anti-ai.md` section 0). Where would a viewer leave? Fix that before touching lines: reorder within a section, merge beats that repeat, cut a beat that changes nothing (`rules/craft.md` section 1).
2. **Every paragraph earns the next** (`rules/craft.md` section 2). Rewrite "and then" hand-offs as but/therefore, start sections at the tension, end them when the work is done.
3. **Cut about 10% of the words** (`rules/craft.md` section 9): filler, restated points, explanations of what was just shown, setup before tension, recaps. Land within ±10% of the target length. If the cut would take it under −10%, stop cutting and say so; never pad to reach the length. The final must not be longer than the draft.
4. **Line by line:** rewrite any line that fails the read-aloud test or sounds unlike `client/examples/`. Then do the counts in `rules/anti-ai.md` section 7 against the section 4 limits, and fix every line over a limit.

What may change: wording, sentence order, which beat goes first inside a section, transitions, how an example already in the draft is told. What may **not** change: no new points, facts, stories or claims; every `[S#]` and `[S-##]` sentence keeps its meaning, numbers and strength; story details stay as the bank has them; lines under "Protect in revision" stay unless a fact check forces a change; catchphrases stay at the client's frequency.

## Write it

1. Write `07-final.md` (same format, tags kept), starting with `<!-- written by Claude (/revise), <date> -->`. Run the five questions in `rules/anti-ai.md` section 7 once more before saving.
2. After the script, add a line with `---` and **Writer notes**: words before → after (and % cut), estimated minutes, the biggest structural change you made in pass 2, every open `[bracket]`.
3. Add a `## Revision log` section at the end of `06-critique.md`: each issue, then fixed or declined, and why; then one line on pass 2 (what moved, what was cut).

**Then give the user a pre-recording checklist:**
- every `[S#]` used in the final with its URL, to click and confirm before recording
- every open `[bracket]` that still needs filling
- the word count and estimated minutes

After the video is recorded, the user saves what the client actually said as `08-recorded.md`: the client's edited script, or once it's published:
`.venv/Scripts/python tools/pull.py video <URL> --out videos/<folder>/08-recorded.md`
Then `/learn <folder>`.

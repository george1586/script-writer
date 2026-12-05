---
name: revise
description: Step 7 of the script pipeline. Claude revises the draft using the critique and writes 07-final.md plus a pre-recording checklist. Use when the user runs /revise or asks to apply the feedback.
argument-hint: <video folder>
---

# /revise: the final script

Read `05-draft.md`, `06-critique.md` and the same context as `/draft`: the rules, `client/voice.md`, `client/examples/`, `client/lessons.md`, `client/stories.md`, `03-outline.md` and `04-sources.md`.

1. **Go through every issue in the critique.** Fix it, or decline it with a one-line reason, for example: "the client says this in examples/03", or "the fix needs a fact we don't have, so it's now a bracket". Problems from the fact and story check are never declined: fix the line or turn it into a `[bracket]`.
2. **Keep every line under "Protect in revision"** unless a fact check forces a change.
3. **Add nothing new:** no new points, facts or stories at this stage.
4. Write `07-final.md` (same format, tags kept), starting with `<!-- written by Claude (/revise), <date> -->`. Run the four questions in `rules/anti-ai.md` section 7 again before saving.
5. Add a `## Revision log` section at the end of `06-critique.md`: each issue, then fixed or declined, and why.

**Then give the user a pre-recording checklist:**
- every `[S#]` used in the final with its URL, to click and confirm before recording
- every open `[bracket]` that still needs filling
- the word count and estimated minutes

After the video is recorded, the user saves what the client actually said as `08-recorded.md`: the client's edited script, or once it's published:
`.venv/Scripts/python tools/pull.py video <URL> --out videos/<folder>/08-recorded.md`
Then `/learn <folder>`.

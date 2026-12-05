---
name: draft
description: Step 5 of the script pipeline. Claude writes the full script in the client's voice from the approved outline and the checked sources. Use when the user runs /draft or asks to write the script for a video.
argument-hint: <video folder>
---

# /draft: the script

**Read everything below in full, in this order.** The examples are the most important input, so don't skim them.

1. `rules/anti-ai.md`, `rules/craft.md`, `rules/youtube-structure.md`, then the scripts in `inspiration/` (skip files starting with `_`): the ones named on the brief's **Inspiration** line, or, if it's still in brackets, all of them (more than five: the ones whose "Good for" fits). Learn what their "What I like" notes and breakdowns point to (the user's "My breakdown" outranks Claude's), or where a file has neither, what you judge works in it: how the hook works, the structure, pacing, transitions, how ideas are explained.
2. `client/voice.md`. It must say `Completed: Yes`; if not, stop and suggest `/build-voice`.
3. Every transcript in `client/examples/`, then `client/lessons.md`, `client/rubric.md`, `client/stories.md`
4. From the video folder: `00-brief.md`, `02-research.md`, `03-outline.md` (**only `- [x]` bullets are approved**), `04-sources.md`.
   If ticked bullets are marked `(needs source)` and `04-sources.md` is missing, stop and suggest `/sources`, unless the user says to go ahead with `[NEED SOURCE]` gaps.

**Write `05-draft.md`**, starting with `<!-- written by Claude (/draft), <date> -->`, in the script format from `rules/youtube-structure.md`.

- Cover the ticked bullets and nothing else. You may reorder them for retention; say so in the notes.
- **Facts:** only through `[S#]` entries whose verdict is SUPPORTED, or WEAK OR MIXED worded as cautiously as its caveat requires, and whose link check isn't PARTIAL or FAILED. Anything else becomes the client's opinion or a `[NEED SOURCE: ...]`.
- **Stories:** only from the bank, tagged `[S-##]`, details unchanged (you may shorten). If no bank story fits, write the section without one: no `[CLIENT STORY]` gap. Never make up a story or an experience for the client instead (no "when I was a student I..." unless it's in the bank).
- **Voice:** sound like `client/examples/`, apply every lesson, and use the catchphrases at the client's frequency, never more.
- **Inspiration:** borrow techniques, not words. No sentence, phrase, joke or distinctive line from `inspiration/` may appear copied or closely paraphrased, and their facts and stories don't count as sources. Where the client's voice and an inspiration script pull different ways, the client wins.
- **Craft:** before writing, answer the takeaway question in `rules/craft.md` section 8 for yourself. Every section must change something for the viewer (section 1) and hand off to the next with a but/therefore (section 2). If the outline sets up a running example, it comes back in every step.
- **Length:** target minutes × wpm from `client/voice.md`. Aim for the top of the ±10% window (about target +8%): `/revise` cuts roughly 10% and should land on target.
- **Three passes, privately:** write the whole draft without stopping to judge it; then answer the five questions in `rules/anti-ai.md` section 7 and do its counts against the section 4 limits; then revise against your own answers. Don't include those answers in the file.

After the script, add a line with `---` and then **Writer notes**: word count and estimated minutes, any reordering compared with the outline, every open `[bracket]`, the lessons you applied, and which inspiration scripts you drew on and for what.

Tell the user the length and the number of open brackets. Next step: `/critique <folder>`.

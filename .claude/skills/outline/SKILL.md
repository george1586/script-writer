---
name: outline
description: Step 3 of the script pipeline. Claude turns the brief and the research into 03-outline.md with bullets for the user to tick. Use when the user runs /outline or asks to plan or outline a video.
argument-hint: <video folder>
---

# /outline: the plan the user approves

Read: `00-brief.md`, `02-research.md`, `rules/youtube-structure.md`, `rules/craft.md`, `client/voice.md`, `client/stories.md`, `client/lessons.md`. If `02-research.md` is missing, stop and suggest `/research`.

Also read the scripts in `inspiration/` (skip files starting with `_`): the ones named on the brief's **Inspiration** line, or, if it's still in brackets, all of them (if there are more than five, the ones whose "Good for" fits this video). Where a file has the user's "What I like" note or "My breakdown", follow it first (it outranks Claude's breakdown); where it has neither, judge for yourself what works in it. Use them for hook directions, section order and pacing, and say which one an idea comes from, e.g. "(like `x.md`'s cold open)". Never take their facts, stories or wording.

Write `03-outline.md`, starting with `<!-- written by Claude (/outline), <date> -->`:

The brief may hold nothing but a keyword. Everything it leaves in `[brackets]` is yours to propose from the research, clearly marked as a proposal for the user to accept: the viewer, the goal, 2–3 possible angles (from the research gaps, each as a `- [ ]` choice under an `## Angle` heading, with ★ on the one you recommend), the points, and a default CTA of subscribing.

1. **Packaging:** core claim, idea, viewer, title promise, curiosity gap, transformation, what the viewer has already tried, and the mechanism (see `rules/youtube-structure.md`). The core claim comes first and must be a point, not a topic; propose one and mark it for the user to confirm.
2. **Title options:** 3–5, each naming the pattern from the research it uses.
3. **Hook directions:** 2–3 options, each described in a line or two (which belief it challenges, which gap or story it uses). Not finished hook lines: those get written in the draft.
4. **Sections, in viewing order.** Under each section heading, every candidate point is an unticked checkbox `- [ ]`, followed by labels:
   - `(brief)` the client asked for it · `(common n/N)` covered by n of N competitor transcripts · `(gap)` competitors miss it, with the reason from the research · `(overlap)` in the brief AND common among competitors
   - `(needs source)` if it makes a factual claim · `(story: S-03)` if a bank story fits it
   - Put ★ in front of the points you recommend, with a few words of reasoning. Recommend every `(overlap)` point and the strongest gaps.
   Don't tick anything: ticking is the user's job.
5. **Stories:** which bank stories fit where (including any `/research` just added). If none fits, the video goes without a story: say so in one line. Don't create `[CLIENT STORY: ...]` gaps and don't ask the user for stories.
6. **Length plan:** target minutes × the client's wpm from `client/voice.md` = target words, split across the sections.
7. **CTA:** from the brief.

Then **stop**. Tell the user to open `03-outline.md`, tick the bullets to keep (`- [x]`), edit or add freely, collect any missing stories, and then run `/sources <folder>`.

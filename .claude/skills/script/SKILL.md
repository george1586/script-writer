---
name: script
description: Runs the whole script pipeline for one video in order (research, outline, sources, draft, critique, final), explaining each step and pausing only where the user is needed. Use when the user runs /script, or asks to make, write or run a whole script or video in one go.
argument-hint: (nothing: it asks) | <topic to search> [auto] | <video to continue>
---

# /script: the whole pipeline in one go

Runs steps 1 to 6 back to back for one video, showing the user what happens at every step. It pauses at two places only: picking the points after the outline, and the final checklist. With `auto` on, it doesn't pause after the outline: it takes the ★ recommendations and the ★ angle. Say so in the plan if `auto` is on.

**It picks up where it left off.** Each step's output file shows whether that step is done, so running `/script` again on the same video skips finished steps and continues with the first missing one. Never redo a finished step unless the user asks.

## Starting: what `$ARGUMENTS` can be

Everything is optional:
- **Nothing:** ask, as below.
- **The name, or part of the name, of a folder in `videos/`** (not `_template`): continue that video.
- **Anything else:** it's the topic of a new video, used as the search keyword. A trailing `auto` turns auto mode on.

**Asking.** Send one message and wait for the reply:

```
### New script
What's the video about? Write it the way a viewer would search YouTube, e.g. how to study for exams

Optional, in the same reply:
  • anything the client wants: an angle, points to include, things to avoid, length (default 12 min), call to action
  • auto → I take my recommended points instead of asking you after the outline

Example reply:  how to study for exams · the client hates productivity apps · auto

Or continue an unfinished video:
  1. 2026-12-exam-tips (stopped at: picking the points)
```

Only show the "continue" lines if there are unfinished videos (folders in `videos/` without `07-final.md`, newest first, at most 5), each with the step it stopped at. Without any, leave that part out.

**Reading the reply.** A number continues that video. Otherwise:
- The search phrase is the keyword.
- Everything else goes into the brief as the client's wishes, in the matching fields: angle, points, avoid, length, CTA.
- `auto` turns auto mode on.
Don't ask follow-up questions about optional fields.

**Naming a new video:** `videos/<YYYY-MM>-<slug>`, where the slug is 2–4 key words of the keyword, lowercase, with hyphens (e.g. `2026-12-study-for-exams`). If that folder already exists, add `-2`. Create it as `/new-video` does, from `videos/_template/00-brief.md`.

## How to run each step

For each step, read the recipe in `.claude/skills/<step>/SKILL.md` and follow it, with these changes for this mode:
- Where a recipe says to stop, or to tell the user the next command, show the step's result block (below) and carry on. The only pauses are the two checkpoints in this file.
- Don't ask whether to reuse existing data: reuse it.
- Run `tools/pull.py`, `tools/month_search.py` and `tools/gemini.py` in the background (`run_in_background`), because Gemini steps can take over 10 minutes. Wait for the completion notice; don't poll and don't start the next step before it arrives.
- If a step fails and its recipe has a fallback (Claude instead of Gemini), use the fallback, say so in the result block, and continue.

## What the user sees

Before each step, show this block, filled in:

```
### Step <n> of 6 · <name> · <who> · ~<minutes>
<one line: what happens in this step, for this video>
<one line: what the user does now, usually "Nothing, just wait.">
```

After each step, show:

```
✓ <name> done → <file path>
  • <2–3 bullets: the most useful result, with numbers>
```

Keep everything else short: no long explanations between steps.

## The steps

**Step 0 · Setup (not counted, no block, only speak if something is missing)**
- Get the video as described in "Starting" above: continue an existing folder, or create a new one from the topic.
- Check `client/voice.md`. If it doesn't say `Completed: Yes`, stop before any other work and ask in one message: "The client's voice profile isn't built yet, and the draft needs it. Paste the client's channel link and I'll build it first (about 5 minutes)." Then run the `build-voice` recipe and continue.
- Show the plan in 4 lines at most: the video folder, the keyword, which steps are already done, roughly how long the rest will take, and whether `auto` is on.

| Step | Name | Recipe | Who | Time | Done when |
|---|---|---|---|---|---|
| 1 | Research | `research` | YouTube data, then Gemini | 8–15 min | `02-research.md` exists |
| 2 | Outline | `outline` | Claude | 1–2 min | `03-outline.md` has ticked `- [x]` bullets |
| 3 | Sources | `sources` | Gemini, then Claude checks links | 5–8 min | `04-sources.md` exists, or no ticked bullet says `(needs source)` |
| 4 | Draft | `draft` | Claude | 2–4 min | `05-draft.md` exists |
| 5 | Critique | `critique` | Gemini | 3–6 min | `06-critique.md` exists |
| 6 | Final | `revise` | Claude | 2–3 min | `07-final.md` exists |

Skip step 3 when no ticked bullet is marked `(needs source)`, and say so in one line.

## Checkpoint 1: picking the points (after step 2, unless `auto`)

`03-outline.md` exists but nothing is ticked. Show the choices in the terminal so the user doesn't have to open the file:

```
### Your turn: pick what goes in the video
Angle:
  A ★ <angle> (<label>)
  B   <angle> (<label>)
Titles: <the 3–5 title options on one line each>
Points:
  1 ★ <point, 10 words max> (<labels>)
  2   <point> (<labels>)
  ...
Stories: <the bank stories the outline uses, e.g. "S-03 (failed first exam) in section 2", or "none found, the script goes without one">

Reply with:
  ok                → take everything marked ★
  A 1 2 5 7         → just these (letters for the angle, numbers for points)
  ok -3 +<a point>  → the ★ ones, minus 3, plus your own point
  edit              → you'll edit videos/<folder>/03-outline.md yourself; say "done" when finished
```

Number the points straight through all sections in viewing order. Then wait for the reply. When it comes, tick the chosen bullets (`- [x]`) in `03-outline.md`. Add any new point the user wrote as a ticked bullet labelled `(user)`, and add `(needs source)` if it makes a factual claim. Add the line `<!-- points picked by the user in chat, <date> -->` under the header comment, and continue with step 3. If the reply is unclear, ask once, briefly.

## Checkpoint 2: the final checklist (after step 6)

```
### Your script is ready → videos/<folder>/07-final.md
<word count> words · ~<minutes> min · critique verdict: <READY/REVISE> · <n> issues fixed, <n> declined

Before you send it to the client:
  ☐ Click each source and check the number is there:
      [S1] <URL>
      ...
  ☐ Fill or cut each gap:
      [NEED SOURCE: ...]
      ...
  ☐ Read it out loud once.

Reply "show" to print the script here, or tell me what to change.
After it's published: /learn <name> <video link>
```

That's the end of the run. If the user asks for changes afterwards, edit `07-final.md` following the same rules as `/revise`.

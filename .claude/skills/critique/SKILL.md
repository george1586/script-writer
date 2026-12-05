---
name: critique
description: Step 6 of the script pipeline. Gemini critiques the draft against the rubric, sources and voice; falls back to the critic agent. Use when the user runs /critique or asks for feedback on a draft.
argument-hint: <video folder>
---

# /critique: a second opinion from a different model

1. **Find the folder** (see CLAUDE.md). `05-draft.md` must exist.
2. **Run Gemini:**
   `.venv/Scripts/python tools/gemini.py --prompt prompts/critic.md --out videos/<folder>/06-critique.md videos/<folder>/05-draft.md videos/<folder>/03-outline.md videos/<folder>/00-brief.md videos/<folder>/02-research.md videos/<folder>/04-sources.md client/voice.md client/examples client/lessons.md client/stories.md client/rubric.md rules/anti-ai.md rules/craft.md rules/youtube-structure.md inspiration`
   (Leave out `04-sources.md` if it doesn't exist. `inspiration` is a folder: files starting with `_` are skipped automatically.)
3. **If Gemini fails,** use the `critic` agent: give it the video folder path and ask for the critique. Save what it returns to `06-critique.md` with `<!-- written by Claude (critic agent, Gemini unavailable), <date> -->` as the first line.
4. **Don't edit the critique.** Tell the user the verdict, any score below 4, and the issue titles. If you disagree with an issue (for example, it flags a phrase the client really says in `client/examples/`), say so now and why. You'll act on that in `/revise`.

Next step: `/revise <folder>`.

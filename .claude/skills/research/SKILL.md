---
name: research
description: Step 1-2 of the script pipeline. Pulls competitor data and the client's own videos for a video, has Gemini write 02-research.md, and has Gemini find the client's stories, which go into the story bank once their quotes check out. Use when the user runs /research or asks to research a video.
argument-hint: <video folder>
---

# /research: competitor data, research report and the client's stories

1. **Find the folder** as described in CLAUDE.md, using `$ARGUMENTS`. Read `00-brief.md`. If the keyword is still in `[brackets]`, stop and ask for it.
2. **Pull the data**, one after another (about 3–5 minutes in all). If `01-data/summary.md` already exists, ask whether to reuse it or pull fresh (in `/script`, reuse it).
   - Competitors: `.venv/Scripts/python tools/pull.py competitors "<keyword>" --out videos/<folder>/01-data`
   - This month's uploads: `.venv/Scripts/python tools/month_search.py "<keyword>" --out videos/<folder>/01-data/this-month --max 15`. Run it even if `this-month/` already has files: it only tops up.
   - The client's own videos on the keyword, most viewed first: `.venv/Scripts/python tools/pull.py client-topic "<keyword>" --out videos/<folder>/01-data/client`. If it finds none, or `client/channel.json` doesn't exist yet, that's fine: carry on.
   If YouTube asks to sign in or blocks requests, re-run that command with `--cookies-from-browser firefox` (or `chrome` with Chrome closed), and tell the user if it still fails.
3. **Run Gemini twice, at the same time,** both in the background:
   - Research: `.venv/Scripts/python tools/gemini.py --prompt prompts/research.md --out videos/<folder>/02-research.md videos/<folder>/00-brief.md videos/<folder>/01-data`
   - Stories: `.venv/Scripts/python tools/gemini.py --prompt prompts/stories.md --out videos/<folder>/02-stories.md videos/<folder>/00-brief.md client/stories.md client/examples videos/<folder>/01-data/client`. Leave out `videos/<folder>/01-data/client` if it doesn't exist. Skip this run entirely if `client/examples/` has no transcripts, and say so in one line.
   If either fails, show the error and do that step yourself from the same prompt file and inputs, with `<!-- written by Claude (/research fallback), <date> -->` as the file's first line. In `/script`, do this without asking.
4. **Stories into the bank.** If `02-stories.md` says `No stories found.`, say so in one line and move on: the script goes without a story. Otherwise:
   - Run `.venv/Scripts/python tools/check_quotes.py videos/<folder>/02-stories.md`. It checks each quote word for word against its transcript and marks it OK or FAILED.
   - Add every OK story that isn't already in `client/stories.md` (same video, same events) to the bank, with the next free `S-##` number, in the bank's format:
     - **What happened**, **Points it can make** and **Details that must stay exact:** from Gemini's entry.
     - **Source:** `<video title> (<URL>)`, then the checked quote.
     - **Approved by client:** `told in their own video (found automatically <date>, quote checked)`.
     - **Used in:** left empty.
   - Never add a FAILED story. Never change existing bank entries.
5. **Spot-check the research.** Pick three claims in `02-research.md` that cite a transcript file and check them against that file. If any are wrong, add a short "Checked by Claude" note under the header comment listing what didn't match. Don't silently rewrite Gemini's report.
6. **Report in 8 lines or fewer:**
   - the strongest topics, the 2–3 best gaps, and which brief points are crowded and which are open
   - stories: how many found, which were added (with their `S-##`) and which fit this video, and how many failed the quote check; or "no stories found, the script goes without one"
   Next step: `/outline <folder>`.

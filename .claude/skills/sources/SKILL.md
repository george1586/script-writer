---
name: sources
description: Step 4 of the script pipeline. Gemini finds studies and data for the approved outline bullets, then Claude checks every link. Use when the user runs /sources or asks to find sources or studies for a video.
argument-hint: <video folder>
---

# /sources: evidence for the approved points

1. **Find the folder** (see CLAUDE.md). `03-outline.md` must contain at least one ticked `- [x]` bullet. If none are ticked, stop and remind the user to tick the points they want first.
2. **Run Gemini:**
   `.venv/Scripts/python tools/gemini.py --web --prompt prompts/sources.md --out videos/<folder>/04-sources.md videos/<folder>/03-outline.md videos/<folder>/00-brief.md`
   This runs in two passes (agy's `search_web` can't open pages): Gemini searches, `gemini.py` downloads every candidate page itself and prints `ok` or `skip` for each, then Gemini writes `04-sources.md` from the downloaded text with the web off. Pages that load their text with JavaScript (such as facebook.com/business/help) are read in a headless Chrome; PDFs are read if `pypdf` is installed; sites that refuse bots (HTTP 403) stay unavailable.
   If the result says no page could be read, or it lists no URLs, report that along with the skipped pages and any "agy notices" the tool printed. Don't fill sources in from memory.
3. **Check every link yourself.** For each `[S#]` entry with a URL, open the page with your web fetch tool and check that the figure or quote under "What it actually says" is really there, or is clearly supported by the page. Add one line to the entry:
   - `- Checked by Claude: OK, figure found on the page`
   - `- Checked by Claude: PARTIAL, page loads but the figure isn't on it (say what the page does say)`
   - `- Checked by Claude: FAILED, page doesn't load or doesn't exist`
   Don't change Gemini's other lines and don't add new sources. `/draft` treats PARTIAL and FAILED like NOT FOUND unless the user checks the page and changes the line.
4. **Report:** how many claims were sourced, weak, not found and failed the check, and which approved bullets now have no support. Next step: `/draft <folder>`.

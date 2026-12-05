---
name: inspiration
description: Saves a script or video the user likes into inspiration/ with a short breakdown of what makes it work, so /outline and /draft learn its craft. Use when the user runs /inspiration, or says they like a script or video and want it used as inspiration, a reference or a model.
argument-hint: <YouTube URL(s), file path, or pasted script> [what you like about it]
---

# /inspiration: add scripts the user likes

`$ARGUMENTS` can hold several links or files: handle each one the same way. Don't ask the user questions; their note is optional.

1. **Get the script:**
   - YouTube URL: `.venv/Scripts/python tools/pull.py video <URL> --out inspiration/<slug>.md`, where `<slug>` is a short name from the title, lowercase, with hyphens.
   - File path or pasted text: save it as `inspiration/<slug>.md`, word for word. Don't tidy or rewrite it.
   Never overwrite an existing file; pick another name.
2. **Write the breakdown yourself.** Read the whole script and note what makes it work, in 3–6 short bullets: how the hook works in the first 30 seconds, the structure, pacing, rehooks and transitions, how it explains ideas, how it ends. Name the technique and point to where it happens; don't quote long passages.
3. **Add this header at the very top** of the file:
   ```
   # Inspiration: <title> (<creator, or "unknown">)
   Source: <URL, file path, or "pasted by the user">
   What I like: <the user's own words if they gave any, otherwise "not given">
   Good for: <kinds of video it's a model for, e.g. "explainers", "story-led videos">
   My breakdown: <only if the user gave a breakdown of their own: their words, unchanged; otherwise leave this line out>
   Breakdown (by Claude):
   - <technique and where it happens>
   Added: <date>
   ---
   ```
4. **Tell the user** in a few lines: what was saved, the breakdown in one line per script, and that they can correct it or add "What I like" any time by editing the file.

Files the user drops into `inspiration/` by hand without this header still count: /outline and /draft analyse them themselves. To give them a header too, the user can run `/inspiration inspiration/<file>`.

---
name: learn
description: Step 8 of the script pipeline. Compares the final script with what the client actually recorded and adds lessons to client/lessons.md. Use when the user runs /learn or says a video was recorded or published.
argument-hint: <video folder> [published video URL]
---

# /learn: get closer to the client's taste with every video

1. **Get `08-recorded.md`.** If it's missing and `$ARGUMENTS` contains a YouTube URL, run:
   `.venv/Scripts/python tools/pull.py video <URL> --out videos/<folder>/08-recorded.md`
   Otherwise ask the user for the client's edited script and save it there unchanged.
2. **Compare `07-final.md` with `08-recorded.md`, section by section.** If the recording is auto captions, ignore punctuation, capitalization and misheard words. Look for what the client cut, added, reworded, reordered or ad-libbed.
3. **Write down at most 5 lessons.** Each one is a rule general enough to use on the next video (not "changed word X in line 12"), with the evidence: what we wrote and what the client said. Skip one-off ad-libs that don't show a pattern.
4. **Add them at the top of `client/lessons.md`** under today's date and the folder name, in its format. If a new lesson repeats an existing one, merge them. If a lesson has now come up three times, suggest moving it into `client/voice.md`, and ask before doing it.
5. **New stories:** if the client told a story that isn't in `client/stories.md`, propose an entry with `Approved by client: no`, using only what they actually said.
6. Show the user the lessons as a short list.

---
name: build-voice
description: One-time setup for the script pipeline (re-run to recalibrate). Pulls the client's best transcripts and fills client/voice.md from them. Use when the user runs /build-voice, sets up a client, or asks to update the voice profile.
argument-hint: [client channel URL]
---

# /build-voice: the client's voice profile

1. **Get transcripts.** If `$ARGUMENTS` contains a channel URL, run:
   `.venv/Scripts/python tools/pull.py client <URL>`
   This saves `client/channel.json`, `client/recent.csv` and the top 5 transcripts by views into `client/examples/`. If fewer than 3 transcripts end up in `client/examples/`, stop and ask the user for more (another URL, or transcripts saved as `.txt` files in that folder).
2. **Read every transcript fully** before writing anything. Note which ones are creator captions (punctuated) and which are auto captions (no punctuation, misheard words). Judge sentence length and rhythm from creator captions where you can, and never from auto-caption punctuation.
3. **Measure pace.** For each transcript: words ÷ minutes (the Length is in its header). Use the median.
4. **Fill `client/voice.md`** following its template.
   - Every field needs evidence: a short quote and the file it came from. Describe how the client speaks.
   - Under "What the client believes", only put stances they state outright in a video, with the file. Never infer beliefs, goals or biography.
   - Five words: if a word would fit any channel in this niche, replace it with one that only fits this client.
   - If the transcripts disagree (for example, older videos sound different from newer ones), say so under Questions for the client. Don't average them into a voice that matches neither.
   - Anything the transcripts can't show stays in `[brackets]`, with a matching question for the client.
   - Set `Confirmed by: ghostwriter only` (the user changes it once the client has read it) and `Completed: Yes`. Add a Change log row.
5. **If `client/voice.md` was already completed,** recalibrate instead: update fields that have new evidence, log every change in the Change log, and ask before changing anything the client confirmed.
6. **Show the user:** the five words with evidence, the pace, three signature lines, and the questions for the client. Ask them to correct anything that's off. Then suggest filling `client/stories.md` (voice memos from the client are the best source).

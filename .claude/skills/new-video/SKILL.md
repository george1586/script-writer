---
name: new-video
description: Step 0 of the script pipeline. Creates a new video folder with a brief. Use when the user runs /new-video or wants to start a new video or script.
argument-hint: <short name> ["keyword"] [anything else the client wants]
---

# /new-video: start a video

1. Make the folder `videos/<YYYY-MM>-<name>/`, using today's year and month and the short name from `$ARGUMENTS` in lowercase with hyphens for spaces. If no name was given, ask for one. If the folder already exists, stop and say so.
2. Copy `videos/_template/00-brief.md` into it and fill in whatever the user gave you: keyword, length, angle, points, stories, CTA. If they gave a topic but no separate keyword, use the topic as the keyword. Leave everything else in `[brackets]`; never guess what the client wants.
3. Only the keyword is required. If it's there, tell the user the brief is ready and the next step is `/research <name>`. Mention in one line that they can add an angle or points to the brief first, but don't have to. If there's no keyword, ask for it in one line.

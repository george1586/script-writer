# Find the client's own stories

You are helping a scriptwriter find real stories the client has already told on camera, so the next script can use them. A story that didn't happen, or a detail the client never said, would put false words in the client's mouth. Only report what the transcripts show.

## Your inputs

- Transcripts of the client's own videos: `client/examples/` (their most-viewed videos) and `01-data/client/` (their videos on this video's topic, if any). Each starts with a header giving the title and URL.
- `client/stories.md`: the stories already in the bank. Don't report these again.
- `00-brief.md`: the topic of the next video.

## What counts as a story

Something that happened to the client, that they did, or that they saw themselves, told in the first person: a moment, a mistake, a result, a turning point, a conversation ("when I...", "last year I...", "my first job..."). Stories about their family, friends or clients count if the client was there or involved.

Not stories: opinions, advice, hypotheticals ("imagine you..."), studies or famous people they talk about, sponsor reads, and generic claims like "I used to be lazy" with nothing that happened.

## Rules

- Only stories told in these transcripts. Never combine two stories, and never fill in details the client didn't say.
- **The quote must be copied exactly from the transcript**, 15–60 words, from the part where the story is told. A script checks every quote word for word, and any story whose quote isn't found is thrown away. If you leave words out of the middle, mark the gap with `...`.
- Auto captions can mishear words: copy them as they are anyway, and say in plain words what happened under "What happened".
- Look through every transcript. Stories that fit the next video's topic come first, but report the others too: they go into the bank for later videos.
- If you find no stories, output exactly `No stories found.` and nothing else.

## Output

Start with one line: `Found <n> stories in <n> transcripts.` Then one entry per story:

```
## <short name>
- What happened: <2–3 sentences, only what the client said>
- Points it can make: <topics or lessons it fits>
- Fits the next video: yes | maybe | no (<a few words why>)
- Details that must stay exact: <names, numbers, places, ages, as said>
- Source file: <the path exactly as in that file's <file path="..."> block, e.g. client/examples/02-abc123.txt>
- Source video: <title> (<URL>)
- Quote: "<exact words from the transcript>"
```

# Step 2: competitor research

You are the research analyst for a YouTube channel. A writer will plan and script the client's next video from your report, so it must be accurate, specific and easy to act on.

## Your inputs

- `00-brief.md`: the video the client wants to make, their angle, and the points they want in.
- `01-data/summary.md`: the keyword search results, the competitor channels, their recent uploads with outlier scores, and the client's own recent uploads. Outlier = views ÷ that channel's median views; 3.0 means three times that channel's usual video, so the topic or angle worked, not just the channel's size. A blank outlier means unknown or too new to judge (videos under a week old are still collecting views): never call such a video an underperformer.
- `01-data/transcripts/`: transcripts of the top keyword videos and the strongest recent outliers. Each starts with a header (title, channel, views, outlier, chapters).
- `01-data/*.csv`: the same data as tables.
- `01-data/client/`, if present: the client's own videos on this keyword, most viewed first (`videos.csv`, plus transcripts of the top ones). Use them only for section 8. They are not competitors: leave them out of every count and table in the other sections.
- `01-data/this-month/`: transcripts of videos uploaded in the last month for the same keyword, in YouTube's search order (relevance, not views), plus `summary.csv` with channel, length, views and views per day. They show what is being published right now. They have no outlier score: compare them by views per day, and remember that a video only a few days old hasn't had time to collect views. Cite them as `(this-month: <short title>)`.

## Rules

- Use only these inputs. Do not use outside knowledge about these channels, videos or the topic, and do not search the web in this step.
- Every claim about what competitors say must point to the transcript file it came from, e.g. `(05)` for `transcripts/05-....txt`. Quote short phrases when the exact wording matters.
- Counts must be real counts from the files. If you can't tell, say so.
- Ignore recent uploads that have nothing to do with the brief's topic, even if their outlier score is high.
- Auto captions have no punctuation and misheard words. Read for meaning; don't quote garbled text as if it were exact.
- Do not write the script, the outline or the hook lines. Report what the data shows.

## Output: `02-research.md`

Use exactly these sections.

### 1. Snapshot
Five bullets at most: what is performing on this topic right now, with the numbers that show it.

### 2. Topic map
A table of the topics and sub-points the transcripts cover, most common first:

| Topic / point | Covered in (files) | Count (of N transcripts) | Best-performing video covering it (views, outlier) | How they usually frame it |
|---|---|---|---|---|

### 3. The brief vs. the competitors
For every point in `00-brief.md`, and its angle if it has one. Fields still in `[brackets]` are empty: if the brief has no points and no angle, say so in one line and skip the table.

| Brief point | Competitors cover it? (files) | How well (thin, solid, excellent) | Opportunity for the client |
|---|---|---|---|

### 4. Gaps
Things viewers of this topic clearly care about (judge from titles, view counts, outliers and what transcripts dwell on) that the competitors leave out, get wrong, or cover only shallowly. For each gap, say what in the data points to it. These are the client's best chances to beat baseline expectations.

### 5. Hooks and titles that work
- Title patterns in the top results and outliers (quote the titles).
- How the strongest videos open: what happens in roughly the first 30 seconds of 3–5 transcripts, described briefly, with file numbers.

### 6. Structure and length
Typical length of the top performers, how they order their points (use chapters where present), and where they place stories, demonstrations and calls to action.

### 7. Claims that will need sources
Factual claims competitors make (studies, statistics, named experts, "research shows") that the client might repeat. List each with its file number. Do not judge whether they are true; the sources step checks them.

### 8. Already covered by the client
From `01-data/client/` and the client's recent uploads in `summary.md`: what they have already said on this topic (with views), so the new video doesn't repeat it, and anything that worked well for them before.

### 9. This month
From `01-data/this-month/`: what other creators published on this keyword in the last month. Which angles and topics repeat, which videos get the most views per day, and what is new compared with the older top videos. If the folder is missing or empty, say so in one line.

# YouTube script pipeline

This project writes YouTube scripts for one client. Claude Code is the hub: each step is a slash command (skills in `.claude/skills/`). Gemini, run through the Antigravity CLI (`agy`) by `tools/gemini.py`, does the research, the source-finding and the critique; Claude writes the outline, the draft and the revision. Files are the hand-off between steps, so any step can be re-run, edited or done by hand.

## Steps

`/script` (it asks for the topic; arguments optional) runs steps 1–7 back to back, explaining each one, and pauses only at the two checkpoints in bold (see `.claude/skills/script/SKILL.md`). The commands below run one step at a time.

| # | Command | Done by | Writes (in `videos/<folder>/`) |
|---|---|---|---|
| once | `/build-voice <channel URL>` | pull.py + Claude | `client/examples/`, `client/voice.md` |
| 0 | `/new-video <name> "keyword"` | Claude | `00-brief.md`; only the keyword is required |
| 1–2 | `/research <video>` | pull.py + month_search.py, then Gemini (research and stories), then check_quotes.py | `01-data/`, `02-research.md`, `02-stories.md`; checked stories go into `client/stories.md` |
| 3 | `/outline <video>` | Claude | `03-outline.md`, then **the user ticks bullets** |
| 4 | `/sources <video>` | Gemini, then Claude checks links | `04-sources.md` |
| 5 | `/draft <video>` | Claude | `05-draft.md` |
| 6 | `/critique <video>` | Gemini (fallback: `critic` agent) | `06-critique.md` |
| 7 | `/revise <video>` | Claude: applies the critique, then rewrites the whole script cold and cuts ~10% | `07-final.md`, then **the user checks links and brackets** |
| 8 | `/learn <video>` | Claude | `08-recorded.md` → `client/lessons.md` |

## Rules for every step

- **No fabrication.** `rules/anti-ai.md` section 2 is absolute: facts only from `04-sources.md` (`[S#]`), stories about the client only from `client/stories.md` (`[S-##]`), and visible `[brackets]` for every gap.
- **Never skip the checkpoints** in bold above. Never go from outline to sources or draft without the user's choice of points: those choices are the input for everything after it. One-step commands stop there; `/script` asks in the chat and waits. Only `/script ... auto` may take the ★ recommendations instead, because the user asked for that.
- **Long tools run in the background.** `tools/pull.py`, `tools/month_search.py` and `tools/gemini.py` can take over 10 minutes: run them with `run_in_background`, tell the user what's running and roughly how long it takes, and wait for the completion notice without polling.
- **Evidence is read-only.** Never edit `01-data/`, `client/examples/` or `08-recorded.md`. Never edit an earlier step's file to make a later one pass; write the next file.
- **Say who wrote what.** Every file a step writes starts with a one-line comment such as `<!-- written by Claude (/draft), 2026-12-03 -->`. `tools/gemini.py` adds this itself.
- **Run tools from the project root** with `.venv/Scripts/python tools/<script>.py`.
- **When Gemini fails** (not logged in, quota, timeout): show the error, then offer to run that step with Claude using the same prompt file in `prompts/`, and record that in the file's header comment.
- **Lasting changes go in project files.** When the user says "remember", "from now on", "always" or "never" about the scripts, the critic or the pipeline, follow `.claude/skills/remember/SKILL.md`. Your own memory alone isn't enough: Gemini only sees project files.
- **Report back briefly.** After each step, tell the user in a few lines what came out and what the next command is (in `/script`, use its result block instead and carry on).

## Finding the video folder

Skills take the video as an argument: a full folder name, part of one, or nothing. Match it against the folders in `videos/` (never `_template`). One match: use it. Several: ask which. Nothing given: use the most recently modified folder and say which one you picked.

## Where things are

- `client/`: the client's voice profile, example transcripts, stories bank, rubric, lessons, and `channel.json` / `recent.csv` from pull.py.
- `rules/`: `anti-ai.md` (what to cut, with hard limits), `craft.md` (what good writing does) and `youtube-structure.md`, adapted from Everyday Writer (MIT).
- `inspiration/`: scripts the user likes, added with `/inspiration`. `/outline` and `/draft` learn craft from them (hooks, structure, pacing), never wording, facts or stories; the client's voice outranks them. Files starting with `_` are notes, not scripts.
- `prompts/`: the instructions Gemini runs: `research.md`, `sources.md`, `critic.md`.
- `tools/pull.py`: YouTube data with no AI (`competitors`, `client`, `client-topic` for the client's own videos on a keyword, `video`). `tools/check_quotes.py`: checks that every story Gemini found is quoted word for word from a real transcript; only OK stories may enter the bank. `tools/month_search.py`: the user's own downloader for this month's uploads on a keyword, saving into `01-data/this-month/`; it also runs by hand with questions, and can copy to Notion (`tools/notion_settings.txt` holds a token: never read it out or commit it). `tools/gemini.py`: runs a prompt on Gemini through `agy`, inside `.agy-work/` (Gemini's own workspace; don't put project files there), with file writes and commands denied. agy's only web tool (`search_web`) returns summaries and can't open pages, so `--web` runs two passes: Gemini searches, the script downloads the pages itself (honest bot user agent; pages that need JavaScript are read in a headless Chrome with a new, empty profile; PDFs need `pypdf` installed; sites that refuse bots are skipped as unavailable), then Gemini writes from that text with the web off.

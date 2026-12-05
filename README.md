# YouTube script pipeline

Research with Gemini, outline and script with Claude, critique with Gemini, all from Claude Code. No API keys: it runs on your Claude and Google AI Pro subscriptions, through Claude Code and the Antigravity CLI.

## One-time setup

> **Typing commands yourself:** the commands in this README are written the way Claude Code runs them (`.venv/Scripts/python ...`). In PowerShell, write `.\.venv\Scripts\python ...` instead; in cmd, `.venv\Scripts\python ...`. Always from inside the `yt-scripts` folder. Inside Claude Code you don't type them at all: the slash commands run them.

0. **Python environment** (only on a new computer, or if `.venv` is missing; never copy `.venv` between machines). In PowerShell, inside the folder: `python -m venv .venv` then `.\.venv\Scripts\python -m pip install -r requirements.txt`.
1. **Sign in to the Antigravity CLI (`agy`).** Google AI Pro accounts can't use Gemini CLI since June 2026; `agy` replaced it. Install it once in PowerShell with `irm https://antigravity.google/cli/install.ps1 | iex`. Then open a **new** PowerShell window and run `cd C:\Users\georg\yt-scripts`, `mkdir .agy-work -Force`, `cd .agy-work`, then `agy`. Choose the personal Google account option, sign in with the AI Pro account, and **trust the folder**. Run `/model` to see Gemini 4 Neon, then `/quit`. Check it from the `yt-scripts` folder with (PowerShell):
   `.\.venv\Scripts\python tools\gemini.py --check`
   If the model name differs from `gemini-4-neon-high`, change `MODEL` at the top of `tools/gemini.py` (`agy models` lists them).
2. **Open Claude Code here:** `cd C:\Users\georg\yt-scripts` then `claude`.
3. **`/build-voice https://www.youtube.com/@ClientHandle`** pulls the client's 5 most-viewed transcripts into `client/examples/` and writes `client/voice.md`. Read it, fix what's wrong, and send the client the questions at the bottom. Swap in any videos the client is prouder of.
4. **Stories fill themselves.** Every `/research` has Gemini look for stories the client told in their own videos. A tool checks each quote word for word, and the stories that pass go into `client/stories.md`. If none are found, the script goes without a story. To add your own, paste them to Claude: "add this to the story bank: ...".
5. **Read `client/rubric.md`** and adjust it to what the client cares about.

## Every video: one command

```
/script
```

It asks what the video is about. Reply with the topic the way a viewer would search it, plus anything the client wants, all in one line, e.g. `how to study for exams · the client hates productivity apps`. You can also skip the question: `/script how to study for exams`.

Then it runs everything in order, from research to the final script (about 30 minutes), and tells you at each step what's happening and how long it takes. It stops twice:

1. **After the outline:** it lists the angles and points in the terminal, with ★ on its recommendations. Reply `ok` to take the ★ ones, numbers to choose (`A 1 2 5`), `ok -3 +<your own point>` to adjust, or `edit` to change the file yourself.
2. **At the end:** a checklist of source links to click and gaps to fill. Reply `show` to see the script, or say what to change.

Add `auto` to your reply (or `/script how to study for exams auto`) to skip the first stop and take the ★ recommendations. If you close Claude Code halfway, type `/script` again: it lists unfinished videos and continues the one you pick from where it stopped.

## Every video: one step at a time

Use these to re-run a single step or to go step by step.

| Command | What happens | What you do |
|---|---|---|
| `/new-video study-tips "how to study effectively"` | creates `videos/2026-12-study-tips/00-brief.md` with the keyword filled in | nothing more is required; add an angle or points if the client has them |
| `/research study-tips` | pulls ~15 competitor channels and 15 transcripts (2–3 min), plus up to 15 of this month's uploads on the keyword (`month_search.py`, ~1 min), then Gemini writes `02-research.md` (5–10 min) | skim it |
| `/outline study-tips` | Claude writes `03-outline.md` with labelled, recommended (★) bullets | **tick the bullets you want** (`- [x]`), edit freely |
| `/sources study-tips` | Gemini searches for studies for the ticked bullets, Claude opens every link to check it | skim `04-sources.md` |
| `/draft study-tips` | Claude writes `05-draft.md` in the client's voice | read it aloud |
| `/critique study-tips` | Gemini scores it against the rubric, checks every fact tag, lists the top 5 issues | read the issues |
| `/revise study-tips` | Claude applies the critique, rewrites the whole script cold, cuts ~10%, writes `07-final.md` and a checklist | **click every source, fill every `[bracket]`**, send to the client |
| `/learn study-tips <URL>` | after publishing: compares the script with what the client said and adds rules to `client/lessons.md` | check the lessons make sense |

Tags in scripts: `[S3]` is source 3 in `04-sources.md`, `[S-04]` is story 4 in `client/stories.md`, and `[NEED SOURCE: ...]` or `[CLIENT STORY: ...]` mark gaps that must be filled before recording, never guessed.

## Changing things so they stick

Tell Claude with `/remember`, e.g. `/remember never open with a question` or `/remember the critic is too picky about length`. It saves the rule in the right file below and tells you where. Saying "from now on…" or "never…" in plain words works too. Rules you give this way outrank everything else, and the Gemini critic checks them as well.

To do it by hand instead, edit:

| Problem | Edit |
|---|---|
| Doesn't sound like the client | `client/voice.md`, better transcripts in `client/examples/`, and run `/learn` after every video |
| Sounds generic or "AI" | add the phrases to `rules/anti-ai.md` section 3 |
| Bad structure or hooks | `rules/youtube-structure.md` |
| Flat, padded or list-like writing | `rules/craft.md`, and the limits table in `rules/anti-ai.md` section 4 |
| Research misses things | `prompts/research.md`, or pull more data: `tools/pull.py competitors --help` |
| Critic too picky or too soft | `prompts/critic.md` (what it checks, max issues, output) and `client/rubric.md` (the 10 scores and when a script is READY) |
| A rule for this client's scripts | `client/lessons.md`, as `## <date> · from the user` then `- **Rule:** ...` |

## Scripts you like

Save scripts you want the writing to learn from in `inspiration/`: just drop the files in, or run `/inspiration <YouTube link(s)>` (or `/inspiration` and paste a script). Claude saves it with its own short breakdown of what makes it work; adding a few words about what you like is optional. `/outline` and `/draft` then borrow the craft (hook, structure, pacing), never the wording, facts or stories, and the client's voice still wins. To use only some of them for one video, name the files on the **Inspiration** line of its brief. Details: `inspiration/_README.md`.

## This month's videos, by hand

`tools/month_search.py` downloads transcripts, thumbnails and views of videos uploaded this month for a search term. `/research` runs it for you, but you can also run it yourself and answer its questions:
`.venv/Scripts/python tools/month_search.py`
It asks which video the search is for and saves into that video's `01-data/this-month/`, where `/research` and Gemini pick it up. It can also copy everything to a Notion page; it asks once and keeps the token in `tools/notion_settings.txt`, which you should never share.

## Troubleshooting

- **YouTube errors in pull.py:** update yt-dlp, since YouTube changes often: `.venv/Scripts/python -m pip install -U yt-dlp`. If YouTube asks you to sign in, add `--cookies-from-browser firefox`.
- **Gemini not signed in, or out of quota:** run `agy usage` (quota refreshes every five hours, with a weekly cap), or sign in again as in setup step 1. Every Gemini step falls back to Claude, and the file's first line records which model wrote it. The raw output of the last Gemini run is in `tools/agy-last-run.log`.
- **Don't put project files in `.agy-work/`.** It's Gemini's workspace; `tools/gemini.py` writes its input there.
- **Rebuild the Python environment:** `python -m venv .venv` then `.venv/Scripts/python -m pip install -r requirements.txt`.
- **`/sources` skips pages:** `tools/gemini.py --web` prints `ok` or `skip` for every page. Pages that need JavaScript are read in a headless Chrome or Edge (set `CHROME_PATH` if yours is elsewhere); PDFs need `pypdf` (see above); sites that refuse bots (HTTP 403) stay skipped on purpose.

## Credits

`rules/anti-ai.md`, `rules/craft.md` and `rules/youtube-structure.md` are adapted from [Everyday Writer](https://github.com/Deupaxx/EveryDay-Writer) by KAGUURA, MIT license (`rules/LICENSE-everyday-writer.txt`).

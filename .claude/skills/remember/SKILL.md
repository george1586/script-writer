---
name: remember
description: Saves a lasting change the user wants (a style rule, a phrase to ban, a structure preference, a change to the critic, research or the pipeline) into the right project file, so every future script, Claude and the Gemini critic follow it. Use when the user runs /remember, or says "remember", "from now on", "always", "never", or "stop doing" about the scripts, the critic or the pipeline.
argument-hint: <what to remember, e.g. never start with a question>
---

# /remember: make a change stick

Save it in project files, not only in your own memory: Gemini reads the project files and nothing else, and the next session starts from them.

1. **Pick the one file it belongs in:**

| The change is about | Save it in | Followed by |
|---|---|---|
| How the scripts should sound or what they must or mustn't contain: words, tone, openings, endings, jokes, topics ("never say 'guys'", "always end with a question") | `client/lessons.md`, as a rule **from the user** | outline, draft, revise, critic |
| Hooks, structure, script format, `[ON SCREEN]` notes, CTA placement, as a general habit | `rules/youtube-structure.md`, in the matching section | outline, draft, revise, critic |
| Something that sounds AI-written, to cut in general | `rules/anti-ai.md`, section 3 (words) or 4 (patterns) | draft, revise, critic |
| General writing craft, not specific to this client: pacing, cutting, examples, clarity, transitions | `rules/craft.md`, in the matching section | outline, draft, revise, critic |
| What a good script is, how strictly it's scored, when it's READY | `client/rubric.md` | draft, critic |
| How the critic works: what it checks, how many issues, tone, output | `prompts/critic.md` | critic |
| How research is done or what it reports | `prompts/research.md` | research |
| Which sources count, how they're checked | `prompts/sources.md` | sources |
| What the pipeline does, shows or stops for; defaults like length or number of videos pulled | `CLAUDE.md`, or `.claude/skills/<step>/SKILL.md` for one step | Claude |
| A script to learn from | `inspiration/`: run the `/inspiration` recipe instead | outline, draft |

2. **Write it as a short rule someone could check**, in the file's own style. In `client/lessons.md`, add it at the top of the list:
   ```
   ## <date> · from the user
   - **Rule:** <the rule, in the user's meaning>
   ```
   If it contradicts a line already in that file or a higher-ranking one, replace or delete the old line rather than leaving both, and say which.
3. **Change nothing else.** Don't re-run steps. If the video in progress already has a `07-final.md` or `05-draft.md` that breaks the new rule, offer in one line to apply it there.
4. **Tell the user in two lines:** what you saved and where, and which steps follow it from now on.

If it's unclear which of two meanings the user wants, ask once, briefly.

# Rules: no fabrication, no AI tells

Adapted for spoken YouTube scripts from Everyday Writer by KAGUURA (MIT, see `LICENSE-everyday-writer.txt`).
The writer (Claude) and the critic (Gemini or Claude) both use this file.

---

## 1. Which instruction wins

When two instructions conflict, the higher number wins:

1. This file.
2. `rules/youtube-structure.md`.
3. `inspiration/`, scripts the user likes: their craft (how the hook works, structure, pacing, transitions, how they explain) beats the generic structure rules. Their words never carry over: no copied or closely paraphrased lines, and their facts and stories are not sources.
4. `client/voice.md`, the client's voice profile.
5. `client/lessons.md`, what the client actually changed in past scripts (newest lesson wins).
6. The client's own words in `client/examples/`: direct evidence of how they talk.
7. Rules in `client/lessons.md` marked **from the user**: deliberate instructions, so they beat patterns inferred from old videos.

So if the client really says "Look, here's the thing" in their videos, it is their voice, not an AI tell. Match their frequency. These rules strip machine defaults; they do not replace the client with a different generic voice.

Two things nothing overrides: section 2 (no fabrication) and the read-aloud test in section 7.

---

## 2. No fabrication

A script may only state a fact that comes from one of these:

| Kind of claim | The only allowed source | How it appears in the script |
|---|---|---|
| Study, statistic, number, date, expert, quote | `04-sources.md` | tag it inline: `[S3]` |
| A story about the client's life | `client/stories.md` | tag it inline: `[S-04]` |
| Something about a competitor or a video | `02-research.md` / `01-data` | name the video or channel |
| The client's opinion or angle | `00-brief.md`, `client/voice.md` | no tag needed |

When a line needs something you do not have, do not invent it. Mark the gap visibly and keep writing:

- `[NEED SOURCE: how much sleep improves recall]`
- `[CLIENT STORY: a time a study plan failed]`
- `[CHECK: is this still true in 2026?]`

A specific invented detail is worse than the vague line it replaced, because it sounds credible and the viewer cannot catch it. That includes "studies show", "experts say", "research proves" with no `[S#]` behind it, and round numbers that only feel right.

Opinion, stance, humor, rhythm and voice are not facts. Take positions where the voice profile calls for them.

---

## 3. Words and phrases to cut

Delete on sight unless the client uses them in `client/examples/`:

**YouTube-AI openers and fillers:** in today's video, today we're going to dive into, let's dive in, let's dive right in, without further ado, buckle up, stick around until the end, before we get started, let's get into it, so let's break it down, let's unpack this, picture this, imagine a world where, in a world where.

**Fake suspense:** here's the thing, but here's the kicker, here's the catch, the best part?, and that's not all, but wait, let that sink in, spoiler alert, plot twist (when nothing twists).

**LLM vocabulary:** delve, utilize, leverage, robust, streamline, harness, foster, empower, showcase, underscore, unlock, elevate, supercharge, game-changer, next level, level up, journey (for anything that isn't travel), landscape, realm, tapestry, ecosystem, paradigm, synergy, cornerstone, crucial, pivotal, vital, essential (as filler), seamless, transformative, ultimately.

**Filler transitions:** it's worth noting, it's important to note, notably, importantly, interestingly, needless to say, at the end of the day, when it comes to, in terms of.

**Vague authority:** studies show, research suggests, experts agree, science says, many people believe. Name the source with `[S#]` or cut the claim.

**Fake inclusivity:** whether you're a beginner or a pro, no matter who you are, this is for everyone.

---

## 4. Patterns to cut

One instance is English. A cluster is a tell. Flag clusters, not single uses.

- **Negative parallelism.** "It's not about X, it's about Y." One per script, maximum.
- **Dramatic countdown.** "Not luck. Not talent. Just consistency."
- **Stacked self-Q&A.** "The result? Straight A's. The secret? Spacing." A real question to the viewer is fine ("Have you ever reread a chapter and remembered nothing?"). The tell is the one-word question answered by the speaker, repeated.
- **Tacked-on "-ing" analysis.** "...he dropped out, highlighting the importance of focus."
- **Aphorism formulas.** "Attention is the currency of learning." Say the concrete claim instead.
- **Rule of three everywhere.** Three adjectives, three examples, three beats in every sentence. Vary it.
- **Constant drumbeat of fragments.** Short punchy lines land when they are rare. Ten in a row sound like a trailer.
- **Stakes inflation.** "This will change your life forever." Say what it actually changes.
- **False vulnerability.** "And yes, I've struggled with this too." Real vulnerability is a specific story from `client/stories.md`.
- **Throat-clearing.** Any opening line that is not the hook. The first sentence must do work.
- **Recaps.** "So far we've covered..." and a summary of everything before the outro. Write forward.
- **Signposted ending.** "In conclusion", "to sum up", "to wrap things up".
- **Listicle in a trench coat.** "The first thing... The second thing... The third thing..." unless the video is announced as a list.
- **Moral at the end.** "Remember: success is a marathon, not a sprint."

---

## 5. What NOT to flag

A banned list applied without judgment produces a different machine's writing. None of these is a tell on its own:

- Casual grammar, run-ons, sentence fragments. This is speech.
- "So", "and", "but" at the start of sentences. People talk like that.
- One "honestly", "look", or "here's the thing" in a script where the client says it.
- A real question to the viewer.
- Repetition used for emphasis the way the client does it.
- Slang, jokes, tangents, and asides the client would make.
- An unsourced opinion. Opinions don't need `[S#]`; facts do.

When unsure whether something is the client's voice or a machine default, check `client/examples/`. If the client says it, keep it.

---

## 6. Signs of a human (protect these)

The critic must not sand these off, and revision must keep them:

- **Specific, odd, hard-to-invent detail** from a real story or source.
- **Mixed feelings.** "I think this works, and it still annoys me that it does." Do not resolve it into a clean take.
- **Self-correction and asides.** "Actually, no, it was worse than that."
- **Uneven rhythm.** A four-word line next to a long rambling one. Do not regularize it.
- **A defended opinion.** The client taking a side, even an unpopular one.
- **Verbal habits and catchphrases** recorded in `client/voice.md`.

When a draft has none of these, the problem is not AI patterns. Nobody is home. Adding the client's stories, stance and specifics matters more than deleting another banned word.

---

## 7. Before anything is handed over

Never hand over a first draft. Draft, then answer these privately, then revise:

1. **If a viewer said "this sounds like AI", which line would they point at?** Name the line, not the category.
2. **Does any line state a fact, number, name, quote or story that is not tagged `[S#]` or `[S-##]` or listed in `00-brief.md`?** Every yes is a defect. Tag it, mark the gap, or cut it.
3. **What is the weakest line, and is it load-bearing?** The hook, the core claim and the main story do not get to be the weakest line.
4. **Read-aloud test.** Read every paragraph at the client's pace. Anything you would stumble on, or that nobody would say out loud, gets rewritten.

Then check: no cluster from sections 3–4, nothing from section 6 was removed, every gap is visible in `[brackets]`.

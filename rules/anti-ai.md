# Rules: no fabrication, no AI tells

Adapted for spoken YouTube scripts from Everyday Writer by KAGUURA (MIT, see `LICENSE-everyday-writer.txt`): `core/anti-ai-rules.md` and `core/ai_slop_commandments.md`.
The writer (Claude) and the critic (Gemini or Claude) both use this file. Its partner, `rules/craft.md`, says what good writing does; this file says what to cut.

Section numbers are stable: other files point to them.

---

## 0. The standard

The script either works for the viewer or it doesn't. Nobody cares how long it took or how many steps it went through.

- **Attack the bottleneck.** A weak hook kills everything after it; a vague core claim makes every section vague. Fix the biggest problem before polishing lines.
- **Never coinflip a critical component.** The hook, the core claim and the one example the video leans on do not get rushed, guessed at or left generic. If one of them is weak, the script is weak, whatever the rest looks like.
- **No neutral sentences.** Every line moves the viewer forward or loses them. A line that treads water costs a viewer.
- **Come back to it.** Read it cold, cut, find the part that isn't working and fix it. A first draft is never the final.

---

## 1. Which instruction wins

When two instructions conflict, the higher number wins:

1. This file.
2. `rules/craft.md`.
3. `rules/youtube-structure.md`.
4. `inspiration/`, scripts the user likes: their craft (how the hook works, structure, pacing, transitions, how they explain) beats the generic structure rules. Their words never carry over: no copied or closely paraphrased lines, and their facts and stories are not sources.
5. `client/voice.md`, the client's voice profile.
6. `client/lessons.md`, what the client actually changed in past scripts (newest lesson wins).
7. The client's own words in `client/examples/`: direct evidence of how they talk.
8. Rules in `client/lessons.md` marked **from the user**: deliberate instructions, so they beat patterns inferred from old videos.

So if the client really says "Look, here's the thing" in their videos, it is their voice, not an AI tell. Match their frequency. These rules strip machine defaults; they do not replace the client with a different generic voice.

Three things nothing overrides: section 0 (the standard), section 2 (no fabrication) and the read-aloud test in section 7.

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

Vague prose creates pressure to invent: the fix for "this grew fast" *looks* like a number, the fix for "experts think" *looks* like a name. Both are fabrications. The three honest moves are: use a tagged fact, mark the gap, or drop the claim to the level the evidence supports.

Opinion, stance, humor, rhythm and voice are not facts. Take positions where the voice profile calls for them. A clearly hypothetical example ("say you sell a knee sleeve") is not a fact either, as long as it is said as hypothetical and carries no invented numbers presented as real.

---

## 3. Words and phrases to cut

Delete on sight unless the client uses them in `client/examples/`. These words went from rare to everywhere when LLMs did; the model reaches for them because they sit near "good writing" in its training data, not because they say anything. If a word is there to signal importance, replace it with the specific claim. If no specific claim exists, the sentence has no content: cut it.

**YouTube-AI openers and fillers:** in today's video, today we're going to dive into, let's dive in, let's dive right in, without further ado, buckle up, stick around until the end, before we get started, let's get into it, so let's break it down, let's unpack this, picture this, imagine a world where, in a world where.

**Fake suspense:** here's the thing, but here's the kicker, here's the catch, the best part?, and that's not all, but wait, let that sink in, spoiler alert, plot twist (when nothing twists).

**LLM vocabulary:** delve, utilize, leverage, robust, streamline, harness, foster, empower, showcase, underscore, highlight (verb), unlock, elevate, supercharge, game-changer, next level, level up, journey (for anything that isn't travel), landscape, realm, tapestry, ecosystem, paradigm, synergy, nexus, cornerstone, linchpin, bedrock, testament, intricate, interplay, meticulous, garner, bolster, vibrant, enduring, seamless, transformative, ultimately, certainly, fundamentally, remarkably, profound, groundbreaking, renowned.

**Density words** (fine alone, a tell when three or more share a paragraph): crucial, pivotal, vital, essential, key (adjective), valuable, enhance, align with, deeply, truly, incredibly.

**Significance inflation:** stands as, serves as, marks a pivotal moment, represents a shift, setting the stage for, shaping the future of, reflects a broader trend, leaves a lasting mark, a key turning point. Say what happened; let the viewer judge how big it is.

**Filler transitions:** it's worth noting, it's important to note, it bears mentioning, notably, importantly, interestingly, needless to say, it goes without saying, at the end of the day, when it comes to, in terms of.

**Vague authority:** studies show, research suggests, experts agree, science says, many people believe, observers say, industry reports suggest. Name the source with `[S#]` or cut the claim. There is no middle ground.

**Fake inclusivity:** whether you're a beginner or a pro, no matter who you are, this is for everyone.

---

## 4. Patterns to cut

One instance is English. A cluster is a tell. Flag clusters, not single uses, except where a limit is given: **limits are counts, not vibes. Count them.**

| Pattern | What it looks like | Limit |
|---|---|---|
| **Negative parallelism** | "It's not about X, it's about Y." Also: "The question isn't X. It's Y." / "Not because X, but because Y." / "No X, no Y, just Z." (A catchphrase the client really uses in this shape, like one recorded in `client/voice.md`, doesn't count against the limit.) | **1 per script** |
| **Dramatic countdown** | "Not luck. Not talent. Just consistency." | 0 |
| **List of three (tricolon)** | three adjectives, three examples, "who stops, who clicks, who buys" | **1 per paragraph, never in two paragraphs in a row.** More than three real items: name them all. Fewer: say it as a sentence. |
| **Drumbeat fragments** | "Six thousand a week. Every week. No exceptions." | **2 short fragments in a row at most**, and not in every paragraph |
| **Stacked self-Q&A** | "The result? Straight A's. The secret? Spacing." | 1 per script. A real question to the viewer is fine. |
| **Tailing negation** | "...it comes from the data, no guessing." / "No fluff." bolted on the end | 0: write it as a clause ("so you never have to guess") |

Why the limits: the model reaches for these shapes because they look like nuance or rhythm without having to prove anything. "It's not X, it's Y" implies Y by dismissing X instead of showing Y. A tricolon looks thorough without being complete. Fragments fake emphasis. A real person uses each once in a while; the model uses them as a default, and the viewer hears the pattern.

More patterns, flag when they cluster:

- **Tacked-on "-ing" analysis.** "...he dropped out, highlighting the importance of focus." It claims significance without showing any. Make it its own sentence with a real point, or cut it.
- **"Serves as" instead of "is".** "This step serves as the foundation." Say "is". Simple verbs are not a style failure.
- **Passive voice as an escape hatch.** "The budget was wasted." Who wasted it? Use passive only when the doer is unknown or doesn't matter.
- **Adverbs propping up weak verbs.** "It works really well", "grow very quickly". Find the verb or the number.
- **False range.** "From creative to targeting to scaling, everything changes." X and Y aren't a real spectrum.
- **Aphorism formulas.** "Attention is the currency of learning." "Creative is the new targeting." Shapes: *X is the Y of Z*, *X is the new Y*, *X becomes a trap*. Say the concrete claim instead. (If the client has their own catchphrase in this shape, it's theirs: keep it.)
- **Synonym cycling.** Meta → "the platform" → "the algorithm" → "the system" for the same thing. Pick the term the client uses and keep it.
- **Rule of three everywhere, at every level:** three steps, three examples per step, three beats per sentence. Vary the count to what's true.
- **Stakes inflation.** "This will change your business forever." Say what it actually changes.
- **False balance.** "Despite the challenges, it's a huge opportunity." Engage the challenge or drop the pretence.
- **False vulnerability.** "And yes, I've struggled with this too." Real vulnerability is a specific story from `client/stories.md`.
- **Pedagogical condescension.** "Let's break this down", "let me explain why this matters". Start explaining; the viewer will follow.
- **Throat-clearing.** Any opening line that is not the hook. The first sentence must do work.
- **One-point dilution.** The same point restated in three sections dressed up as depth. Say it once, then add proof, a counterpoint or a consequence.
- **Recaps.** "So far we've covered..." and a summary of every step before the outro. Write forward.
- **Signposted ending.** "In conclusion", "to sum up", "to wrap things up", "ultimately".
- **Symmetrical ending.** The outro restates the hook word for word. End on the sharpest point instead (a callback that *pays off* the hook is fine).
- **Listicle in a trench coat.** "The first thing... The second thing... The third thing..." unless the video is announced as a list.
- **Moral at the end.** "Remember: success is a marathon, not a sprint."

**In the script file (the client reads it, the viewer doesn't):** no more than 2–3 em-dashes, no bold or emoji in spoken lines, headings in sentence case unless `client/voice.md` says otherwise.

---

## 5. What NOT to flag

A banned list applied without judgment produces a different machine's writing. None of these is a tell on its own:

- Casual grammar, run-ons, sentence fragments. This is speech.
- "So", "and", "but" at the start of sentences. People talk like that.
- One "honestly", "look", or "here's the thing" in a script where the client says it. Mid-sentence "honestly" is ordinary English; only the standalone theatrical pause ("Is it worth it? Honestly? ...") is a tell.
- A real question to the viewer.
- Repetition used for emphasis the way the client does it.
- One short emphatic line. The tell is the stack, not the line.
- One transition word. A single "however" or "plus" is English; the pile-up is the tell.
- Slang, jokes, tangents, and asides the client would make.
- An unsourced opinion. Opinions don't need `[S#]`; facts do.
- A watched word inside a quote, a product name, or when the script is talking *about* the word.

When unsure whether something is the client's voice or a machine default, check `client/examples/`. If the client says it, keep it. Look for clusters, not instances: one "crucial" means nothing; "crucial" plus a tricolon plus "it's not X, it's Y" plus a recap is a confession.

---

## 6. Signs of a human (protect these)

The critic must not sand these off, and revision must keep them:

- **Specific, odd, hard-to-invent detail** from a real story or source. Never round it off to make a sentence flow.
- **Mixed feelings.** "I think this works, and it still annoys me that it does." Do not resolve it into a clean take.
- **Self-correction and asides.** "Actually, no, it was worse than that."
- **Uneven rhythm.** A four-word line next to a long rambling one. Do not regularize it.
- **A defended opinion.** The client taking a side, even an unpopular one.
- **Era-bound references.** Platform names, features, slang and in-jokes from this year. Models lag; these are strong human signal (and need a source if they're facts).
- **Verbal habits and catchphrases** recorded in `client/voice.md`, at the client's frequency.

When a draft has none of these, the problem is not AI patterns. Nobody is home. Adding the client's stories, stance and specifics matters more than deleting another banned word.

---

## 7. Before anything is handed over

Never hand over a first draft. Draft, then answer these privately, then revise:

1. **If a viewer said "this sounds like AI", which line would they point at?** Name the line, not the category.
2. **Does any line state a fact, number, name, quote or story that is not tagged `[S#]` or `[S-##]` or listed in `00-brief.md`?** Every yes is a defect, even when the invented version sounds better. Tag it, mark the gap, or cut it.
3. **What is the weakest line, and is it load-bearing?** The hook, the core claim and the main example do not get to be the weakest line.
4. **What would you cut if you had to lose 10%?** Then cut it.
5. **Read-aloud test.** Read every paragraph at the client's pace. Anything you would stumble on, or that nobody would say out loud, gets rewritten.

Then count, paragraph by paragraph, against the limits in section 4: negative parallelisms (1 per script), lists of three (1 per paragraph, never two paragraphs running), fragments in a row (2), self-Q&A (1). Check that no cluster from sections 3–4 is left, nothing from section 6 was removed, and every gap is visible in `[brackets]`.

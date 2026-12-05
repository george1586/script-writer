<!-- written by gemini-4-neon-high (Antigravity CLI) from prompts/critic.md, 2026-12-04 -->
# Critique: How to Make Ads That Actually Sell (2026 Step-by-Step)

**Verdict:** REVISE
**Length:** 1,904 words ≈ 11.5 min at 166 wpm (target 12 min)

## Scores
| # | Criterion | Score | Why (one line) |
|---|---|---|---|
| 1 | **Hook** | 4 | First 15 seconds confirm the title promise and frame the pretty-ad vs selling-ad gap with zero throat-clearing. |
| 2 | **Promise kept** | 3 | Covers all five steps, but drops the promised "whole way through" knee-sleeve example after Step 2 and rushes the teased Step 5 payoff. |
| 3 | **Novelty** | 4 | Differentiates cleanly from AI/Canva tutorials with the five-beat structure, format decision, and hook-rate/AOV numbers. |
| 4 | **Proof** | 3 | `[S1]` and `[S2]` match `videos/2026-12-make-ads/04-sources.md`, but Step 5 has an unresolved `[CHECK]` bracket on an on-screen Ads Manager label and Step 3 states an unsourced rule of thumb as general fact. |
| 5 | **Personal** | 4 | Uses `[S-02]`, `[S-03]`, and `[S-04]` accurately with no invented details, though Trybe and "whitelisting the old way" need a quick gloss for new viewers. |
| 6 | **Voice** | 3 | Gets David's catchphrases and practitioner tone right, but the choppy fragment rhythm in Steps 2–4 reads like copywriting rather than his flowing spoken cadence in `client/examples/`. |
| 7 | **Retention** | 3 | Strong rehooks between sections, but Step 5 is the shortest step despite two teases, and Mistakes repeats Step 4 verbatim while introducing an unsetup "one-line brief." |
| 8 | **Ending** | 4 | Authentic "let's bring it home" recap and LinkedIn/X + subscribe CTA matching `client/voice.md`, held back only by the rushed Step 5 climax right before it. |
| 9 | **Length** | 5 | ~1,904 spoken words (11.5 min at 166 wpm) sits squarely inside the ±10% window for a 12-minute target. |
| 10 | **AI tells** | 3 | Zero banned words from `rules/anti-ai.md` section 3, but clusters of staccato fragments and nine rule-of-three lists trigger section 4. |

## Fact and story check
| Tag or line | Problem | Fix |
|---|---|---|
| Step 5: `three-second video views divided by impressions [CHECK: exact column name in Ads Manager, "3-second video plays"?]` and `[ON SCREEN: Hook rate = 3-second video views ÷ impressions · under 25% = bad ad]` | Unresolved `[CHECK]` bracket on a factual Ads Manager UI column name, carried into the on-screen graphic. | Verify the exact column name in Meta Ads Manager before recording (or match David's spoken phrasing in `client/examples/02-4NODG0H2SFk.txt` only after confirming it won't confuse viewers looking at Ads Manager), then remove the `[CHECK]` tag and sync the `[ON SCREEN]` note. |
| Step 3: `"If you have strong performing Reels organically, typically those will do well in the ad account. Same with TikToks."` | Stated as a general rule rather than framed as David's own experience; `videos/2026-12-make-ads/04-sources.md` specifies that his unsourced practice points (including organic Reels as first ads) must be said as his ("in the accounts I run", "what I see"). | Attribute it explicitly to David's experience (e.g., `"In the accounts I see, if you have strong performing Reels organically..."`). |

All `[S1]`, `[S2]`, `[S-02]`, `[S-03]`, and `[S-04]` tags match `videos/2026-12-make-ads/04-sources.md` and `client/stories.md` in numbers, details, and strength, with no invented personal claims.

## Top issues

### 1. Staccato fragments and rule-of-three cluster break David's spoken cadence
- **Line:** `"Him wincing on the stairs. Him sitting out the hike."` (and `"Ten versions of a hook, right? A quick static to see if a message lands. Variations of what's already working."`)
- **Problem:** Across Steps 1–4, the draft relies heavily on short, copywriter-style fragments and repeats rule-of-three lists nine times (e.g., `"AI generators, Canva templates, cinematic product shots"`, `"Reviews on screen, a real customer, a creator who actually wears it"`, `"One campaign. One broad ad set. Your three to five angles inside it"`). That hits two clusters in `rules/anti-ai.md` section 4 (constant drumbeat of fragments; rule of three everywhere) and breaks Rubric #6 (Voice) and `client/voice.md`, which note that David explains in longer chains joined by "and so" and "because" and saves short bursts for imperatives. As a side effect, `"A quick static to see if a message lands"` also slips in an unticked bullet from `videos/2026-12-make-ads/03-outline.md` (Section 4) that contradicts dismissing `"a brand static"` six lines earlier.
- **Fix:** Connect the descriptive fragments in Steps 2–4 into full spoken clauses the way David talks in `client/examples/02-4NODG0H2SFk.txt`, cut `"A quick static to see if a message lands"` (which also breaks up the triplet), and vary list lengths instead of defaulting to threes. Example for Beat 2: `"Show him wincing on the stairs, or sitting out a hike, because you want the viewer thinking 'that's me' before your product ever shows up."`

### 2. Step 5 rushes the teased hook payoff and leaves keep/kill/remake incomplete
- **Line:** `"And then, here's the step almost nobody does. Take the winners and remake them. Same body, new hooks, new first two seconds, right? Show your creators the winners and have them make more of that. And just continue that loop over and over."`
- **Problem:** The hook promises `"the numbers that tell you whether to keep it, kill it, or remake it"` and teases Step 5 twice as `"the one that almost nobody does."` Yet Step 5 is the shortest step in the draft (~178 words), spends only three sentences on remaking winners, and never cleanly connects hook rate and the 2x AOV kill rule to the three promised decisions (keep, kill, remake). Breaks Rubric #2 (Promise kept) and #7 (Retention).
- **Fix:** Give Step 5 another ~50–80 words (trimmed from repetition in Mistakes if needed to stay on target) so David explicitly ties the two approved numbers to keep/kill/remake (under 25% hook rate means the opening failed; 2x AOV without sales means kill it; winners get kept and remade with new first-two-second hooks) and shows one concrete remake pass on the knee-sleeve winner.

### 3. The knee-sleeve example is promised "the whole way through" then disappears
- **Line:** `"So let's use one example the whole way through. Say you sell a knee sleeve. Totally hypothetical."`
- **Problem:** The knee sleeve carries Steps 1 and 2 well, then vanishes completely in Steps 3, 4, and 5—Step 5 even uses an unattached `"$50 AOV"` instead of the sleeve. Breaks Rubric #2 (Promise kept) and the approved running-example bullet in `videos/2026-12-make-ads/03-outline.md` (Section 2: follow one hypothetical product through every step).
- **Fix:** Bring the knee sleeve back in Steps 4 and 5 (dropping those three knee-sleeve angles into the one broad ad set, using `$50` as the hypothetical knee sleeve's AOV, and remaking new hooks for whichever knee-sleeve angle wins)—or, if you keep it in Steps 1–2 only, change `"the whole way through"` so the line doesn't overpromise.

### 4. Trybe and "whitelisting the old way" land unexplained, and the disclosure breaks `[S-04]`'s flow
- **Line:** `"I audited an account that was launching 6,000 ads per week through Trybe [S-04]. And quick disclosure, because you should weigh everything I say against it: I'm the head of paid media at Trybe, so I'm biased, obviously. That's the extreme end."`
- **Problem:** Viewers searching "how to make ads" who are new to David's channel aren't told what Trybe is (or what `"whitelisting the old way"` in Step 3 means), making `[S-04]` and `[S-03]` feel like insider shorthand from `client/examples/01-J_aA4MV-aj4.txt`. Putting the disclosure between `"6,000 ads per week"` and `"That's the extreme end"` also leaves `"That's"` pointing awkwardly at `"I'm biased, obviously"` when spoken aloud. Breaks Rubric #5 (Personal) and #6 (Voice — read-aloud test).
- **Fix:** Add a brief plain-English gloss on the first mention (e.g., `"a creator ad platform called Trybe"`, from `client/examples/01-J_aA4MV-aj4.txt`), keep `"That's the extreme end"` tied clearly to `"6,000 ads a week"`, and in Step 3 anchor `[S-03]` on `"orders per creative"` (already in `client/stories.md`) instead of unexplained `"whitelisting the old way."`

### 5. Mistakes #1 and #4 feel orphaned and repetitive
- **Line:** `"Number one is the one-line brief. \"Make a video about our product.\" That gets you nothing."` (and `"And number four is boosting a post. Don't boost. Run it through Ads Manager with the Sales objective, so Meta can optimize it with your Pixel [S2]."`)
- **Problem:** Writing a creator brief was unticked in `videos/2026-12-make-ads/03-outline.md` (Section 4) and never mentioned in Steps 1–3, so `"the one-line brief"` arrives without setup. Then Mistake #4 repeats the exact `[S2]` sentence already spoken in Step 4 almost word-for-word, making the section feel like a mechanical echo rather than sharp mistakes to avoid. Breaks Rubric #7 (Retention).
- **Fix:** Tie Mistake #1 in one clause to Steps 1–2 (handing a creator `"Make a video about our product"` instead of the angle and five beats you just built), and tie Mistake #4 to Step 3 (don't hit boost on those winning organic Reels—pull them into Ads Manager with the Sales objective so Meta can optimize with your Pixel `[S2]`).

## Protect in revision
Lines that sound most like the client or carry the video. The revision must keep them.
- `"Look up \"how to make ads\" on YouTube right now. Most of what comes up is going to show you how to make an ad look good. AI generators, Canva templates, cinematic product shots. And almost none of them ever launch the ad. They never show you what it sold."`
- `"So, this isn't theory. This is exactly what I'd do in your account if you handed me the login this afternoon."`
- `"Interests tell Meta who to show it to. Creative tells Meta who it's for. And in 2026, the second one wins every single time."`
- `"Not five edits of the same video with different music or different text on the screen. That's still one angle. You just paid to make it five times."`
- `"Because when somebody sees your ad, they're asking one question: has anybody else bought this thing? That's why I personally won't take on a brand that doesn't have any reviews. Social proof comes first."`
- `"And then, this is the part that most people can't do. Leave it alone."`

## Revision log
<!-- added by Claude (/revise, run from /script), 2026-12-04 -->

| Issue | Result | How / why |
|---|---|---|
| Fact check: `[CHECK]` on the hook-rate column name (Step 5) | Kept as a bracket | It needs someone to look inside Ads Manager, so no source can settle it. It's on the pre-recording checklist in `07-final.md`. |
| Fact check: organic Reels tip stated as a general rule (Step 3) | Fixed | Now "In my experience, if you have strong performing Reels organically, typically those will do well in the ad account." |
| 1. Staccato fragments and rule-of-three cluster | Fixed, partly declined | Connected the descriptive fragments in Steps 1–3 into spoken clauses joined by "because" and "and", e.g. Beat 2: "So you show him wincing on the stairs, or sitting on a bench while his friends keep hiking, because...". Cut the unticked "A quick static to see if a message lands". **Declined** for "One campaign. One broad ad set.": that's David's own clipped setup style ("One campaign, one ad set, five creatives in it", examples/02). **Declined** for "AI generators, Canva templates, cinematic product shots": it's on the critic's Protect list. |
| 2. Step 5 rushes the keep / kill / remake payoff | Fixed | Step 5 now opens on keep / kill / remake and ties each number to a decision: low hook rate means change the first two seconds; 2x AOV, then make the call; the winner is kept and remade with new first lines. Step 5 grew from ~180 to ~330 words. |
| 3. Knee sleeve disappears after Step 2 | Fixed | It now runs through Step 3 (a creator over 40 who wears it), Step 4 (the three knee-sleeve angles in one ad set) and Step 5 (a $50 average order, the stairs angle remade with new hooks). |
| 4. Trybe and "whitelisting the old way" unexplained; disclosure breaks the S-04 flow | Fixed | "That's the extreme end" now follows "Six thousand a week" directly. The disclosure is its own paragraph and glosses Trybe in David's own words ("basically TikTok Shop for Instagram", examples/01). S-03 now uses the bank's "done correctly through Trybe" and "orders per creative", and drops "whitelisting the old way" (shortened, no detail changed). |
| 5. Mistakes #1 and #4 orphaned or repetitive | Fixed | #1 now ties back to the steps ("You did all that work on the angle and the five beats, and then you hand a creator 'make a video about our product.'"). #4 is set up in Step 3 ("Just don't hit boost on them. Pull them into Ads Manager") and shortened to one line with [S2]. |
| Protect in revision (6 lines) | Kept | All six kept word for word. |

Length after revision: 2,090 words, about 12.6 min at 166 wpm (target 1,990, ±10%).

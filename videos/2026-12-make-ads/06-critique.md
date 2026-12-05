<!-- written by gemini-4-neon-high (Antigravity CLI) from prompts/critic.md, 2026-12-05 -->
# Critique: How to Make Ads That Actually Sell (2026 Step-by-Step)

**Verdict:** REVISE
**Length:** 2,152 words ≈ 13.0 min at 166 wpm (target 12 min)

## Scores
| # | Criterion | Score | Why (one line) |
|---|---|---|---|
| 1 | **Hook** | 4 | Opens cold on the viewer's search and contrasts "looks good" vs. "sells" with zero throat-clearing; one clunky line in the promise keeps it from a 5. |
| 2 | **Promise kept** | 5 | Walks cleanly through all five promised steps from angle to numbers, with no bait or off-topic detours. |
| 3 | **Novelty** | 5 | Hits three clear gaps in `videos/2026-12-make-ads/02-research.md`: beat-by-beat 15s ad anatomy, static vs. AI vs. creator choice, and the hook-rate/2x-AOV judgment loop. |
| 4 | **Proof** | 3 | `[S1]` and `[S2]` match `videos/2026-12-make-ads/04-sources.md`, but Mistakes #4 slips in an unsourced claim about how Boost works that `[S3]` marked `NOT FOUND`. |
| 5 | **Personal** | 5 | `[S-04]`, `[S-03]`, and `[S-02]` all match `client/stories.md` with exact details, prove three distinct points, and invent nothing. |
| 6 | **Voice** | 4 | Sounds authentically like David's transcripts in `client/examples/` and hits all five traits in `client/voice.md`, with three minor read-aloud stumbles. |
| 7 | **Retention** | 3 | Strong spine, but "and then" hand-offs, a missing Step 3→4 rehook, an early Trybe detour, a false ending before Mistakes, and repeated points create drag. |
| 8 | **Ending** | 4 | Pays off the Step 5 tease and closes cleanly in David's native CTA voice, though L94's false sign-off softens the landing. |
| 9 | **Length** | 4 | At +8.1% (13.0 min vs. 12 min) it is inside ±10% at the upper edge; cutting ~170–200 words of repetition and filler will land it on target. |
| 10 | **AI tells** | 5 | Clean across `rules/anti-ai.md` §§3–4: zero banned vocabulary, 1 negative parallelism (limit 1), 1 self-Q&A (limit 1), 0 tailing negations, no fragment runs or back-to-back tricolons. |

## Fact and story check
| Tag or line | Problem | Fix |
|---|---|---|
| `"because the boost isn't set up with the right objective or the tracking."` (Mistakes #4) | Untagged technical claim about Meta's Boost feature. `videos/2026-12-make-ads/04-sources.md` marked `[S3]` `NOT FOUND`, noted boost goal options have changed, and instructed dropping claims about what a boost optimizes for. | Cut that clause (or mark `[NEED SOURCE: what a boosted post optimizes for]`), keep David's observation (`"in what I see, you don't get any sales"`), and let the following `[S2]` sentence carry the whole reason. |

All other tags (`[S1]`, `[S2]`, `[S-04]`, `[S-03]`, `[S-02]`) match `videos/2026-12-make-ads/04-sources.md` and `client/stories.md` with no added details or untagged stories.

## Top issues

### 1. Unsourced claim about Boost mechanics (`[S3]` was NOT FOUND)
- **Line:** `"You'll get likes, you'll start to get shares, but in what I see, you don't get any sales, because the boost isn't set up with the right objective or the tracking."`
- **Problem:** Breaks **Proof** (`client/rubric.md` #4) and `rules/anti-ai.md` §2. Stating what David sees ("you don't get any sales") is allowed as experience, but asserting `"because the boost isn't set up with the right objective or the tracking"` makes an untagged platform-mechanics claim—the exact area `videos/2026-12-make-ads/04-sources.md` flagged as `[S3]` `NOT FOUND` because boost goal options have changed.
- **Fix:** Delete the `"because the boost isn't set up with the right objective or the tracking"` clause (or tag it `[NEED SOURCE: what a boosted post optimizes for]`), and go straight from David's observation into the `[S2]` Ads Manager recommendation.

### 2. "And then" hand-offs, a missing Step 3→4 rehook, and a false ending before Mistakes
- **Line:** `"AI only makes people better at what they were already good at, and it can't be the person your customer trusts."`
- **Problem:** Breaks **Retention** (`client/rubric.md` #7), `rules/youtube-structure.md` ("Rehook between points"), and `rules/craft.md` §2 ("But / therefore, never 'and then'"). Step 3 ends resolved with no bridge into Step 4 (`"Step number four is the launch..."`), Step 2 and Step 3 lean on list hand-offs (`"Then beat three..."`, `"And beat five..."`, `"And the creator..."`, `"And before you pay anybody..."`) instead of causal Setup → Tension → Resolution bridges like `inspiration/amazon-ppc-keyword-strategy.md`, and Step 5 ends with `"That's the whole game."` right before `"So, before I wrap things up..."`—a double exit cue two minutes before the outro.
- **Fix:** Add a one-line causal bridge at the end of Step 3 naming why great creative still fails if the launch setup starves it; link the five beats in Step 2 by what the viewer still objects to after the previous beat; and turn the Step 5 → Mistakes hand-off into tension rather than a sign-off (e.g., `"That's the whole loop—unless you blow your first batch with one of four mistakes I see constantly."`).

### 3. Step 5's promised payoff stays abstract instead of finishing the knee-sleeve example
- **Line:** `"An ad that's spent two times your order value without a sale gets killed. An ad that's getting sales with a weak hook rate keeps its body and gets a new first two seconds, because the middle is working and the opening isn't. And the ad that sells with a strong hook, you keep."`
- **Problem:** Breaks **Retention** (`client/rubric.md` #7) and `rules/craft.md` §3 ("Show, don't announce" / running example). Step 1 set up three specific knee-sleeve angles (the over-40 stairs buyer, the half-marathon runner, and the gift for dad) and Step 5 introduces three exact calls (kill, remake, keep), yet this paragraph states the rules in generic prose before bringing back only the stairs angle one paragraph later. Compared with `inspiration/amazon-ppc-keyword-strategy.md` (which keeps its lumbar cushion concrete through Cushion A vs. Cushion B), the video's biggest promised payoff tells instead of showing.
- **Fix:** Run the three knee-sleeve ads from Step 1 directly through the kill, remake, and keep calls here (one spends $100 with no sales and gets killed; one gets sales under a 25% hook rate and gets a new first two seconds; the stairs ad sells with a strong hook and gets kept and remade), and cut the R.U.E. tail `"because the middle is working and the opening isn't."`

### 4. Restated points in Mistakes, the L28 disclosure detour, and ~10% trim to hit 12 minutes
- **Line:** `"Number three is judging on day two. One good day is noise, and one bad day is also noise, right? So give it the full seven days and then decide."`
- **Problem:** Breaks **Retention** (`client/rubric.md` #7), **Length** (`client/rubric.md` #9 — 2,152 words vs. 1,990 target), and `rules/craft.md` §§6, 9 (restated points; cut 10% in revision). Waiting seven days is already taught in Step 4, referenced in Step 5, restated here without a new consequence, and repeated in the Recap; Mistake #2 similarly repeats Step 1's `"Not five edits of the same video"`. Earlier, the standalone 44-word Trybe disclosure paragraph breaks the slippery slide between creative volume and `"Creative tells Meta who it's for"`.
- **Fix:** Cut ~170–200 words to land right on ~1,960–1,990 words (~12 min): fold the Trybe disclosure into one tight inline sentence right after `[S-04]` (~25 words saved); tighten Mistakes #2 and #3 so each adds one concrete consequence instead of restating Step 1 and Step 4 (~40 words saved); trim R.U.E. and repeated tails in Step 2 (Beat 1 `"because the guy it describes..."`, Beat 5 `"whatever it is, you want it said in the ad, right?"`, and `"with the hook landing in the first two seconds"`), Step 3 (`"and it can't be the person your customer trusts"`), and Step 5's `"And then"` wrap (~60 words saved); and tighten the 76-word Recap to one punchy loop (~35 words saved).

### 5. Three read-aloud phrasing stumbles
- **Line:** `"So in this video, I'm going to show you how I make ads the way a media buyer does."`
- **Problem:** Breaks **Voice** (`client/rubric.md` #6) and `rules/anti-ai.md` §7 (read-aloud test). `"how I make ads the way a media buyer does"` doubles two clauses awkwardly right in the hook's promise. Two later lines have similar spoken snags: Step 4's `"And so Meta can put them against each other..."` lands as a broken clause after `"right?"`, and `[S-02]`'s `"I just took on a brand... and within 90 days we were spending"` clashes present-recent `"just took on"` with past `"were spending"`.
- **Fix:** Smooth all three for spoken delivery without changing meaning or `[S-02]`'s exact details—for example, `"So in this video, I'm going to show you how to make ads the way a media buyer does"`, `"That way Meta can put them against each other..."` in Step 4, and `"I took on a brand where we started at $25 a day..."` on `[S-02]`.

## Protect in revision
Lines that sound most like the client or carry the video. The revision must keep them.
- `"If you search \"how to make ads\" on YouTube right now, most of what comes up is going to teach you how to make an ad look good, with an AI generator or a Canva template or a slick product shot. And almost none of those videos ever launch the ad, so you never find out if it sold anything."`
- `"So, this isn't theory. This is exactly what I'd do in your account if you handed me the login this afternoon."`
- `"So interests tell Meta who to show it to. Creative tells Meta who it's for. And in 2026, the second one wins every single time."`
- `"Which means if your ad doesn't say who it's for, you're making Meta guess, and guessing is expensive."`
- `"If you skip this beat, your product shows up as the answer to a question nobody's asking yet."`
- `"And that's the beat a pretty product shot can't do for you."`
- `"And that's why I personally won't take on a brand that doesn't have any reviews, guys, because the ads can only show proof that already exists."`
- `"And then, this is the part that most people can't do. Leave it alone."`

## Revision log
<!-- added by Claude (/revise), 2026-12-05 -->

| Issue | Result | How / why |
|---|---|---|
| Fact check: boost "because the boost isn't set up with the right objective or the tracking" | Fixed | Clause cut. David's observation ("in what I see, you don't get any sales") stays, and [S2] gives the reason to use Ads Manager. |
| 1. Unsourced boost claim | Fixed | Same as above. |
| 2. "And then" hand-offs, no Step 3→4 rehook, false ending before Mistakes | Fixed | Beats now hand off by what the viewer still doubts ("But naming him only gets him to stop", "Once he's thinking 'that's me'", "But he's seen products work in ads before", "And once he believes it"). Step 3 ends on "even the right creator ad dies if you launch it in a way Meta can't learn from". "That's the whole game" moved to the recap; Step 5 now ends on "that loop only works if you don't make one of the four mistakes". |
| 3. Step 5 payoff abstract | Fixed | The three knee-sleeve ads from Step 1 go through the calls: gift-for-dad spends $100 with no sale and is killed; the runner ad sells under a 25% hook rate and is remade with a new opening; the stairs ad sells with a strong hook, stays on, and is then remade with five new hooks. R.U.E. tail cut. |
| 4. Restated mistakes, Trybe detour, 10% trim | Fixed | Disclosure folded into one sentence after [S-04], with the gloss kept short ("a creator ad platform"). Mistake #3 now gives a new consequence ("you never find out which one it was"); #2 shortened. Trims across hook, Step 1–3, Step 5, recap. |
| 5. Read-aloud stumbles | Fixed | "how to make ads the way a media buyer does"; "That way Meta can put them against each other"; [S-02] now "I took on a brand where we started at $25 a day..." (details unchanged). Also "filming himself on the stairs". |
| Protect in revision (8 lines) | Kept | All kept; the hook's second line was reworded per the first critique ("looks good vs sells" said once). |

**Pass 2 (cold rewrite):** draft 2,152 → final 2,040 words. Biggest change: Step 5 shows the decision rule on the running example instead of stating it. 82% of the draft's words survive in place (v1's revise kept 93% and grew the script).

<!-- written by gemini-4-neon-high (Antigravity CLI) from prompts/critic.md, 2026-12-05 -->
# Critique: How to Make Ads That Actually Sell (2026 Step-by-Step)

**Verdict:** REVISE
**Length:** 2,147 words ≈ 12.9 min at 166 wpm (target 12 min)

## Scores
| # | Criterion | Score | Why (one line) |
|---|---|---|---|
| 1 | **Hook** | 4 | Opens straight on the "pretty ad vs. ad that sells" contrast with no throat-clearing, though paragraph 2 slightly restates paragraph 1. |
| 2 | **Promise kept** | 5 | Delivers all five promised steps from angle to post-launch numbers with zero bait. |
| 3 | **Novelty** | 5 | Hits the approved gaps cleanly: 5-beat ad anatomy, creator vs. AI decision rule, and hook-rate + 2x AOV math. |
| 4 | **Proof** | 3 | `[S1]` and `[S2]` match `videos/2026-12-make-ads/04-sources.md`, but Mistake 4 states an unsourced platform fact about boosted posts after `[S3]` was marked `NOT FOUND`. |
| 5 | **Personal** | 5 | `[S-04]`, `[S-03]`, and `[S-02]` all match `client/stories.md` with exact numbers and no added details. |
| 6 | **Voice** | 4 | Strongly matches `client/examples/` (auditor tone, catchphrases, "right?" cadence), with a few minor read-aloud stumbles (e.g., line 76's dangling fragment, "filming the stairs"). |
| 7 | **Retention** | 3 | The knee-sleeve running example holds all five steps together, but the 44-word Trybe detour stalls Section 1, Step 3 → Step 4 drops the rehook, and Step 5 tangles its payoff. |
| 8 | **Ending** | 4 | Pays off the creative-volume thesis and uses David's native DM + subscribe CTA; the five-step recap can be tightened. |
| 9 | **Length** | 4 | At +7.8% over 1,992 words, it is inside ±10% and holds roughly a 10% trim of restatement and R.U.E. for `/revise`. |
| 10 | **AI tells** | 4 | Zero banned `rules/anti-ai.md` §3 vocabulary and within all §4 limits (1 non-exempt negative parallelism, 1 self-Q&A, 0 drumbeat runs, 0 tailing negations). |

## Fact and story check
| Tag or line | Problem | Fix |
|---|---|---|
| `"because the boost isn't set up with the right objective or the tracking."` (Mistake 4) | Untagged factual claim about how Meta's Boost button works. `videos/2026-12-make-ads/04-sources.md` marked `[S3]` ("a boost optimizes for cheap clicks, not sales") as `NOT FOUND`, noted boost goal options have changed, and `[S2]` says nothing about boosting or tracking. | Cut the `"because the boost isn't set up with the right objective or the tracking"` clause (or mark `[NEED SOURCE: what a boosted post optimizes for]`). Keep David's observation ("in what I see, you don't get any sales") and give only the sourced `[S2]` reason for Ads Manager. |

All tagged sources (`[S1]`, `[S2]`) and stories (`[S-04]`, `[S-03]`, `[S-02]`) match `videos/2026-12-make-ads/04-sources.md` and `client/stories.md`. Keep the `[CHECK: the exact column name in Ads Manager before the graphic is made]` open bracket for production.

## Top issues

### 1. Unsourced platform claim in Mistake 4
- **Line:** `"You'll get likes, you'll start to get shares, but in what I see, you don't get any sales, because the boost isn't set up with the right objective or the tracking."`
- **Problem:** Breaks **Rubric #4 (Proof)** and `rules/anti-ai.md` §2 (No fabrication). `videos/2026-12-make-ads/04-sources.md` marked `[S3]` as `NOT FOUND` and explicitly advised dropping what a boosted post optimizes for (or marking `[NEED SOURCE]`). Asserting that a boost lacks the right objective or tracking restates the unsupported claim and adds an unverified tracking claim.
- **Fix:** Drop the `"because..."` clause so David only states what he sees in accounts, then pivot directly to the supported `[S2]` reason to use Ads Manager—e.g., `"You'll get likes, you'll get shares, but in what I see, you don't get sales. Run it through Ads Manager with the Sales objective instead..."`

### 2. Step 5 muddles "keep" vs. "remake" and flattens the climax into "and then"
- **Line:** `"An ad that's getting sales with a weak hook rate keeps its body and gets a new first two seconds, because the middle is working and the opening isn't. And the ad that sells with a strong hook, you keep."` / `"And here's the step almost nobody does. Say the stairs angle wins. You take that winner and you remake it, so you keep the body and write five new hooks for it. And then you show that winner to your creators so they can make more of what's working, right? And then whatever won in this batch tells you which angle to go deeper on back in step one."`
- **Problem:** Breaks **Rubric #7 (Retention)** and `rules/craft.md` §2 (but/therefore, never "and then"), §3 (R.U.E.), and §6 (say each point once). Step 5 is the payoff teased in the hook, yet it says you *remake* a weak-hook ad by keeping the body and replacing the opening, says you *keep* the strong-hook winner, and in the very next paragraph says you *remake* that same winner by keeping the body and writing five new hooks. It also over-explains what was just shown (`"because the middle is working and the opening isn't"`), announces `"almost nobody does"` a second time after the Section 5 opener already did, and chains three `"And then"` hand-offs across lines 92–94.
- **Fix:** Separate the three calls cleanly once: 2x AOV with no sale gets killed; sales with a weak hook gets a new opening; a strong-hook winner stays on *and* becomes the template for five new hooks and the next creator brief. Cut the R.U.E. clause and duplicate `"almost nobody does"` line, and replace the `"And then"` chain with cause-and-effect transitions so the loop back to Step 1 lands as a climax.

### 3. The 44-word Trybe disclosure stalls Section 1 right before the thesis
- **Line:** `"And since Trybe is going to come up again, quick disclosure. Trybe is a creator ad platform, it's basically TikTok Shop for Instagram, and I'm the head of paid media there. So I'm biased, obviously, and you should weigh what I say against that."`
- **Problem:** Breaks **Rubric #7 (Retention)** and `rules/craft.md` §1–§2. Right after a passing mention of Trybe in `[S-04]`—and 40 lines before Trybe comes up again in Step 3—a standalone paragraph pitching Trybe as "TikTok Shop for Instagram" halts the momentum between creative volume and the video's core claim (`"Creative tells Meta who it's for"`).
- **Fix:** Keep David's upfront bias disclosure (approved in `videos/2026-12-make-ads/03-outline.md` and core to `client/voice.md`), but fold it into one brisk inline sentence right after `[S-04]` without the mini-pitch—e.g., `"through Trybe—quick disclosure, I'm head of paid media there, so weigh what I say against that."`

### 4. Dropped rehook between Step 3 and Step 4, plus a dangling spoken fragment
- **Line:** `"AI only makes people better at what they were already good at, and it can't be the person your customer trusts."` → `"Step number four is the launch, and I'll keep this one short, because I did a full video on the setup. One campaign, one broad ad set, and your three to five knee-sleeve angles inside it, right? And so Meta can put them against each other and push the budget toward whichever one is working."`
- **Problem:** Breaks **Rubric #7 (Retention)**, `rules/youtube-structure.md` (rehook between points), and **Rubric #6 (Voice — read-aloud test)**. Step 3 ends on a closed takeaway with no pull into Step 4, and Step 4 opens by signaling it's skippable (`"I'll keep this one short"`). Then `"And so Meta can put them against each other..."` is a dangling fragment after a question mark that stumbles when spoken aloud. (Small read-aloud note in Step 3 too: `"filming the stairs on their own phone"` sounds like filming empty stairs—make it filming *themselves* on the stairs.)
- **Fix:** Close Step 3 by naming the next problem—even a great creator ad fails if you launch it in a way Meta can't read—so Step 4 earns its click. Drop the apologetic `"I'll keep this one short"` framing (just call the setup simple and fast), and finish `"And so Meta can..."` as a complete spoken sentence (`"That lets Meta put them against each other..."`).

### 5. Trim ~180–215 words of restatement and R.U.E. for the 10% cut
- **Line:** `"And that's the problem, right? Because an ad that looks good and an ad that sells are two completely different things, and you make them in a completely different order. Meta doesn't care how pretty your ad is. It cares whether the right person stops scrolling and buys."` (plus trimmable tails on lines 26, 50, 62, and 110)
- **Problem:** Breaks `rules/craft.md` §3 (R.U.E.), §6 (say each point once), and §9 (second draft = first draft minus 10%). The draft sits at ~12.9 min against a 12-min target, and the spare ~10% is concentrated in lines that repeat or explain what was already shown: line 12 states line 10's "looks good vs. sells" contrast twice; line 26 spends 25 words introducing and hedging `[S-04]`; line 50 explains the hook example after it already landed (`"because the guy it describes stops scrolling, and that's exactly who you want"`); line 62 repeats `"with the hook landing in the first two seconds"` from line 50; and line 110 re-lists all five steps in 40 words before `"It's simple, but it is hard work"`.
- **Fix:** Combine these trims with the tightening in Issues 2 and 3 to cut ~180–215 words and land right near 1,950–1,990 words (~12 min). In line 12, keep one sharp contrast sentence instead of two (cutting `"Meta doesn't care..."` also removes the draft's only non-exempt negative parallelism); cut the R.U.E. tails on lines 50 and 62; and keep David's `"So, let's bring it home"` cadence on line 110 while compressing the five-step recap into one tighter beat.

## Protect in revision
Lines that sound most like the client or carry the video. The revision must keep them.
- `"So, this isn't theory. This is exactly what I'd do in your account if you handed me the login this afternoon."`
- `"So interests tell Meta who to show it to. Creative tells Meta who it's for. And in 2026, the second one wins every single time."`
- `"Which means if your ad doesn't say who it's for, you're making Meta guess, and guessing is expensive."`
- `"So you show him pulling the sleeve on and walking down those same stairs, in a few seconds, right? And that's the beat a pretty product shot can't do for you."`
- `"And that's why I personally won't take on a brand that doesn't have any reviews, guys, because the ads can only show proof that already exists."`
- `"AI only makes people better at what they were already good at, and it can't be the person your customer trusts."`
- `"It's simple, but it is hard work, right? And the brands that keep feeding Meta new ads every single week are the ones that win."`

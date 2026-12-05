<!-- written by Claude (/sources fallback: Gemini's search returned only summaries and opened no page, see 04-sources-gemini-attempt.md), 2026-12-04 -->
Searched 2026-12-04. 2 claims, 1 sourced (2 entries), 0 weak or mixed, 1 not found.

The other ticked points are David's own opinions and practice, from his videos: creative as targeting, naming the person in the first 2 seconds, creator content beating brand statics, organic Reels as first ads, his hook-rate benchmarks, the 2x AOV kill rule. They need no source, but the script must say them as his ("in the accounts I run", "what I see"), never as industry fact.

## [S1] Meta's own guidance: ad sets start in a learning phase, and learning stabilizes with a minimum of about 50 events over 7 days; avoid unnecessary edits that send an ad set back into learning.
- Outline bullet: "Leave it alone for 7 days: Meta needs about 50 conversions per ad set per week to get out of learning" (Section 5)
- Source: Meta, "Launching your first ad campaign", Meta Developer Center, last updated 2025-06-23. https://developers.meta.com/vr/resources/launch-ad-campaign/ ; and Meta, "Understanding and optimizing your ad campaign", Meta Developer Center, last updated 2026-04-08. https://developers.meta.com/vr/resources/optimize-ad-campaign/
- What it actually says: "To speed up the learning phase, structure your ad sets to achieve a minimum of 50 events over a 7-day period." / "Learning occurs on the ad set level, and the learning period stabilizes with a minimum of 50 events over a 7-day period." / "Avoid making unnecessary edits that cause ad sets to re-enter the learning phase, as it might meaningfully change your performance."
- Strength: official documentation (Meta)
- Caveats: both pages are written for Meta Horizon Store (VR app) advertisers, not e-commerce, though the first says "Regardless of which campaign type you choose, your ad sets will begin with a learning phase". They say "events" (the event the ad set optimizes for), not "conversions"; for a Sales campaign optimizing for purchases, those are purchases. Meta's general Business Help Center articles ("About the Learning Phase", "About learning limited") show the same ~50 optimization events figure in search, but they load their text with JavaScript and could not be opened, so they are not cited. "Don't touch it for 7 days" is David's own rule, not Meta's wording.
- Verdict: SUPPORTED. Say it as "Meta's own guidance says about 50 events in a 7-day window", not as "50 conversions or it fails".
- Checked by Claude: OK, figure found on the page (both pages opened 2026-12-04)

## [S2] In Ads Manager you can choose the Sales objective, which Meta says can be optimized once a Meta Pixel is on your website.
- Outline bullet: "Boosting a post instead of running it through Ads Manager: a boost optimizes for cheap clicks, not sales" (Section 7). This is the safe half of that bullet.
- Source: Meta, "Launching your first ad campaign", Meta Developer Center, last updated 2025-06-23. https://developers.meta.com/vr/resources/launch-ad-campaign/
- What it actually says: "you can select the Traffic or Sales objective (the latter can be optimized with the implementation of a Meta Pixel on your website)."
- Strength: official documentation (Meta)
- Caveats: written for Horizon Store app advertisers; says nothing about boosting.
- Verdict: SUPPORTED
- Checked by Claude: OK, quote found on the page (opened 2026-12-04)

## [S3] A boosted post optimizes for cheap clicks rather than sales.
- Outline bullet: "a boost optimizes for cheap clicks, not sales" (Section 7)
- Source: NOT FOUND
- What it actually says: Meta's help pages on boosting ("Boost a post from your Facebook Page", facebook.com/business/help/347839548598012; "Boost a post on Instagram", facebook.com/business/help/2090822074310288) and on objectives (facebook.com/business/help/1438417719786914) came up in search, but their text loads with JavaScript and could not be read, so they are not cited.
- Strength: none
- Caveats: boost goal options have changed over time. David's own line in his beginner video ("If you're boosting a post on Instagram, typically it will optimize for traffic", 01-data/client/04) is his experience, not a source.
- Verdict: NOT FOUND

## Approved bullets without support
- **Section 7, "a boost optimizes for cheap clicks, not sales":** drop the "cheap clicks" fact. Keep "don't boost, run it through Ads Manager" as David's advice, and give the reason with [S2] (choose Sales, and Meta optimizes it with your Pixel). Or mark `[NEED SOURCE: what a boosted post optimizes for]`.

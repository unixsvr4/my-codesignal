# Research Trail — Capital One CodeSignal GCA Prep

Date compiled: 2026-08-15, updated 2026-08-15 after receiving Capital One's actual assessment-invite email and doing a second research pass to narrow the 4 question types further. This documents what was found, where, and why it shaped the 9-day plan in `README.md`.

## 0. Correction log

- **Weekday labels were wrong in the first draft.** The plan originally labeled 2026-08-15 as "Monday." Verified via `python3 -c "import datetime; print(datetime.date(2026,8,15).strftime('%A'))"` → it's actually **Saturday**. All 9 day headers in `README.md` were corrected against the real calendar: Sat 08-15 through Sun 08-23.
- **Deadline and proctoring details were previously generic/inferred; now sourced from Capital One's actual invite email** (received 2026-08-15, not a secondary source): assessment must be completed before **2026-08-24**; fully digitally proctored (camera, mic, entire-screen share); government photo ID required; one sitting, no pausing; computer only (no mobile); Chrome/Firefox current; ≥500 kb/s internet; CodeSignal account must match the application email; generative AI / external assistance explicitly prohibited during the graded session (not during prep).

## 1. What the GCA actually is

CodeSignal's **General Coding Assessment (GCA)** is a standardized 70-minute, 4-question test used by many companies (Capital One, TikTok/ByteDance, Zoom, Databricks, Brex, DoorDash, Figma, Stripe, Airbnb, Pinterest, etc.) as a first-pass screen instead of a bespoke OA. Key structural facts, consistent across sources:

- All 4 questions are visible from the start of the 70-minute timer; candidates choose their own order and can switch freely.
- Multiple submissions per question are allowed; CodeSignal keeps the **highest-scoring** submission, not just the last one.
- Coding happens in CodeSignal's own browser editor — no external IDE, no copy-paste from outside tools.
- Question shape by slot (converging description across sources):
  - **Q1**: warm-up, ~5–10 min, simple loop/string/array manipulation.
  - **Q2 & Q3**: medium, ~20–25 min each — hash maps, binary search, BFS, basic DP, or 2D matrix work.
  - **Q4**: hardest — advanced DP, harder graph problems, or hashmap-heavy optimization.
- Scoring: sources disagree on the exact numeric scale (one cites 200–600 with 50% to pass and 540+ as a "competitive" bar; another cites 300–850). Both agree the practical takeaway is the same: **you do not need to fully solve all 4 to pass** — partial credit exists, and per-category performance (arrays / graphs / DP, etc.) is now reported separately (2026 scoring update), not just a single aggregate number.
- **2026 change specifically called out**: prior to 2026, a broken/incomplete Q4 was described as "almost worthless" for score purposes; as of the 2026 update, a partial (even TLE) Q4 solution now contributes real points. This directly justifies the plan's "always submit something on Q4, even brute-force" rule.

Sources:
- [What should I expect when I take the GCA? – CodeSignal Knowledge Base](https://support.codesignal.com/hc/en-us/articles/360040370853-What-should-I-expect-when-I-take-the-General-Coding-Assessment-GCA-and-how-is-it-structured)
- [General Coding Assessment (GCA) Rules and Setup – CodeSignal Knowledge Base](https://support.codesignal.com/hc/en-us/articles/360051960134-General-Coding-Assessment-GCA-Rules-and-Setup)
- [CodeSignal GCA: How to Prepare in 2026 - Lodely](https://www.lodely.com/blog/codesignal-gca)
- [How to Score High on the Codesignal General Coding Assessment - Fonzi](https://fonzi.ai/blog/codesignal-gca-practice)
- [Control - CodeSignal General Coding Assessment Guide for 2026](https://trycontrol.app/blog/codesignal-general-coding-assessment-guide-2026)
- [CodeSignal Interview Tips: Pass the GCA in 70 Minutes (2026) - AceRound](https://www.aceround.app/blog/codesignal-interview-tips-ai/)
- [Cracking the CodeSignal General Coding Framework — Kevin Jin, Level Up Coding](https://levelup.gitconnected.com/cracking-the-codesignal-general-coding-framework-fc0cd08c156e)
- [CodeSignal Prep Guide - InterviewDB](https://www.interviewdb.io/guides/codesignal-prep-guide)
- [CodeSignal assessment what to expect - GCA Guide 2026 - AllyNerds](https://www.allynerds.com/blogs/allynerds/guides/codesignal-assessment-what-to-expect-gca-guide-2026-029a03)

## 2. Capital One–specific signal

Blind (teamblind.com) threads specific to Capital One's CodeSignal step corroborate the general format and add company-specific color:

- Assessment is ~70 minutes, 4 questions, typically described as roughly 2 easy / 1 medium / 1 hard.
- **You don't need all 4 fully correct to advance.** Community advice: solve Q1–Q2 solidly first, then attempt Q4 — even getting to a time-limit-exceeded (TLE) but logically-correct submission on the hardest question was reported as "good enough" to move to the interview loop.
- For the Senior/Lead SWE track specifically, the loop after the OA is: recruiter phone screen → CodeSignal OA → a "power day" of 4 virtual interviews (2 technical, 1 situational, 1 behavioral).

Sources:
- [capital one code signal - Blind](https://www.teamblind.com/post/capital-one-code-signal-goesm5zv)
- [capital online assessment - Blind](https://www.teamblind.com/post/capital-online-assessment-4bxthrny)
- [preparing for capital one coding assessment - Blind](https://www.teamblind.com/post/preparing-for-capital-one-coding-assessment-uvqjwjyn)
- [Top 10 Capital One CodeSignal Questions You Should Prepare For in 2026 - FinalRoundAI](https://www.finalroundai.com/blog/top-10-capital-one-code-signal-questions-you-should-prepare-for)
- [9+ Tips: Capital One Software Engineer Interview Guide](https://ddg.wcroc.umn.edu/?p=41478)

## 3. Deep-dive: narrowing the 4 question types

The user's premise — that with deeper research the 4 question types can be narrowed further than generic "easy/medium/hard" labels — held up. Two sources moved this from generic to concrete:

**3a. CodeSignal's own blog publishes real example questions labeled by slot.** This is the strongest primary-ish source found (CodeSignal itself, not a third-party prep site), from `codesignal.com/blog/example-codesignal-questions/`:

| Slot | Example given | What it's actually testing |
|---|---|---|
| Q1 | Local-window array transform: `b[i] = a[i-1] + a[i] + a[i+1]` for every index, with out-of-bounds treated as 0 | Clean boundary/edge-case handling under a trivial algorithm — described directly as testing "core programming skills," not cleverness |
| Q2 | Find substrings of a larger string matching a structural pattern (their example: a vowel/consonant shape) | String scanning + a classifier predicate, not exact string matching |
| Q3 | Tetris-style falling-shape simulation on a 2D grid: collision detection against filled cells/walls, then clearing completed rows | Matrix traversal *and* simulation combined — this is a materially different shape than pure grid-BFS (which other sources report as an *alternate* Q3), so the plan drills both |
| Q4 | Count index pairs `(i, j)`, `i ≤ j`, where `nums[i] + nums[j]` is a power of 2 | Hashmap/lookup-table optimization — structurally a generalized Two Sum (multiple valid targets instead of one) |

This table is the single highest-value finding of this research pass: it turns "Q3 is medium, probably matrix or graph" into "Q3 is very plausibly a grid-simulation-with-collision problem specifically," which is a distinct-enough pattern that it earned its own bonus drill in the plan (Day 7) separate from pure matrix transforms (Day 5) and pure grid-BFS (Day 6).

**3b. A Capital-One-specific (not generic-CodeSignal) prep source lists 10 recurring problem types** reported by candidates for this exact company's assessment track, from `finalroundai.com/blog/top-10-capital-one-code-signal-questions-you-should-prepare-for`: neighbor-sum array transform (matches 3a's Q1 example almost exactly — corroboration, not coincidence), group anagrams, largest rectangle in histogram (monotonic stack), shortest path in a binary maze (grid BFS), valid parentheses (stack), coin change (1D DP), level-order binary tree traversal (BFS), maximum-sum sliding window of fixed size k, two-pointer pair-sum on a sorted array, and most-frequent-character frequency analysis (hashmap).

This is a secondary/aggregator source (a paid interview-prep company, not Capital One or CodeSignal directly), so it's treated as **directional signal, not confirmed fact** — no primary source publishes Capital One's actual question bank, and question banks are known to rotate. But two data points stood out enough to add net-new drills to the plan: **stack (valid parentheses / bracket-matching family)** and **basic 1D DP (coin change)** don't appear anywhere in the original 6-pattern plan (arrays, strings, hashmaps ×2, matrices, graphs, simulation) and were reported independently in this list, so both were added as Day 8 weak-area drills — cheap insurance for two patterns the original plan had zero coverage of.

**Net effect on the plan:** no day's core structure changed, but every day now has a "confirmed pattern" bonus drill wired to either 3a's official example or the general format research, and Day 8 gained two new problem types (stack, DP) it didn't have before.

## 4. Best video/course resources found

There is no dedicated, high-quality "CodeSignal GCA" video walkthrough series specifically — search results turned up mostly blog/SEO content (practicetestgeeks.com, lodely.com, allynerds.com, trycontrol.app, aceround.app) repeating the same format facts, plus one general-purpose YouTube overview:

- [CodeSignal Test 2026: Technical Assessment Exam Prep Training Tips](https://www.youtube.com/watch?v=oVxS48BIlB4) — general orientation to the CodeSignal test experience/UI; useful once for environment familiarity, not for algorithm content.

**The stronger prep resource by far is generic pattern-based DSA video content**, since GCA questions are drawn from the same standard pattern space (arrays/hashing, two pointers, sliding window, binary search, BFS/DFS, DP) as LeetCode-style interviews:

- **[NeetCode](https://neetcode.io/)** — the primary recommendation. Free YouTube channel with per-problem video explanations plus curated lists:
  - [NeetCode 150 — Arrays & Hashing playlist](https://www.youtube.com/playlist?list=PL_97vI-C8EX87glwX2xcMfFZTCinDEm8n)
  - [NeetCode 150 Ep.1: Arrays & Hashing Explained](https://www.youtube.com/watch?v=IiDuXLqV6e4) — ~2-hour masterclass covering the whole Arrays & Hashing topic in one sitting; good for Day 1–3.
  - [Blind 75 list, with video solutions](https://neetcode.io/practice/practice/blind75) — smaller, higher-signal subset if 9 days feels tight; every problem links a NeetCode video.
  - [NeetCode 150 full list](https://neetcode.io/practice/practice/neetcode150) — organized by topic in the exact order used in this plan (Arrays & Hashing → Two Pointers → Sliding Window → Binary Search → Graphs → DP).
- **CodeSignal's own practice arena** (inside codesignal.com, login required) — several sources independently recommend doing **at least 3 full timed practice GCAs directly on CodeSignal's platform** before the real thing, since it's the only way to rehearse the actual editor/UI under time pressure. This is why Days 7 and 8 of the plan are full mocks pulled from CodeSignal's own arena where possible.

## 5. How the research shaped the plan

- **Topic order** (Arrays → Strings → Hash Maps I/II → 2D Matrices → Graphs → Simulation) follows the NeetCode roadmap ordering, which is itself pattern-dependency-ordered (hashing underpins later graph/DP work), and matches the four focus areas the user specified.
- **Two full 70-minute mocks (Days 7 and 8)** were added because every source independently stressed that *timed, environment-realistic rehearsal* — not just untimed problem-solving — is what actually moves GCA scores, and community advice explicitly recommends 3+ timed CodeSignal-platform mocks pre-test. Given the 9-day window, 2 full mocks (Day 7, Day 8) plus daily timed drills was the balance struck.
- **"Always submit something on Q4"** is directly from the 2026 scoring-update finding (partial credit now counts) plus the Capital One Blind thread (TLE-but-logical Q4 attempt was reported sufficient to advance).
- **Day 9 taper with no new material** reflects standard spaced-repetition/interview-prep best practice (confirmed across multiple prep-guide sources): cramming new patterns the day before underperforms consolidating what's already been drilled.
- **DevOps-flavored framing** in each day (log/metric aggregation via hashmaps, service-dependency graphs via BFS/DFS, config-matrix bounds checking, deploy-rollout state machines via simulation, efficient I/O/string-building) was authored to bridge the generic DSA patterns to the Lead SWE DevOps JD's actual domain (`job_desc_capitalone_lead.txt`: Python scripting, distributed systems, Kubernetes/Terraform/AWS, build/deploy tooling) — not sourced externally, since no resource specifically targets DevOps-flavored CodeSignal prep.
- **The Day 7/8 "confirmed pattern" bonus drills and the Day 8 stack/DP additions** come directly from §3 above — the deep-dive pass the user asked for turned four generic difficulty bands into four concrete, sourced problem shapes.
- **Weekday labels and the deadline/proctoring section** were corrected/added directly from Capital One's actual invite email (received 2026-08-15) rather than inferred or left generic — see §0.

## 6. Open questions / things to verify closer to test day

- Exact scoring scale (200–600 vs 300–850) is unconfirmed — conflicting secondary sources, no primary CodeSignal documentation found stating the current scale definitively. Doesn't change prep strategy either way.
- ~~Whether Capital One's specific GCA instance is proctored~~ — **resolved**: confirmed digitally proctored (camera, mic, full-screen share, government ID) directly from the invite email; folded into `README.md`'s Proctoring & Logistics section and Day 9.
- Capital One's actual question bank is not publicly documented anywhere found — §3's slot-mapping table is CodeSignal's own general examples (which may or may not be the literal questions Capital One's instance draws from) plus a third-party aggregator's candidate reports for this specific company. Treat the pattern *categories* as reliable, the exact example problems as illustrative rather than guaranteed to recur verbatim.

# Research Trail — Capital One CodeSignal GCA Prep

Date compiled: 2026-08-15. This documents what was found, where, and why it shaped the 9-day plan in `README.md`.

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

## 3. Best video/course resources found

There is no dedicated, high-quality "CodeSignal GCA" video walkthrough series specifically — search results turned up mostly blog/SEO content (practicetestgeeks.com, lodely.com, allynerds.com, trycontrol.app, aceround.app) repeating the same format facts, plus one general-purpose YouTube overview:

- [CodeSignal Test 2026: Technical Assessment Exam Prep Training Tips](https://www.youtube.com/watch?v=oVxS48BIlB4) — general orientation to the CodeSignal test experience/UI; useful once for environment familiarity, not for algorithm content.

**The stronger prep resource by far is generic pattern-based DSA video content**, since GCA questions are drawn from the same standard pattern space (arrays/hashing, two pointers, sliding window, binary search, BFS/DFS, DP) as LeetCode-style interviews:

- **[NeetCode](https://neetcode.io/)** — the primary recommendation. Free YouTube channel with per-problem video explanations plus curated lists:
  - [NeetCode 150 — Arrays & Hashing playlist](https://www.youtube.com/playlist?list=PL_97vI-C8EX87glwX2xcMfFZTCinDEm8n)
  - [NeetCode 150 Ep.1: Arrays & Hashing Explained](https://www.youtube.com/watch?v=IiDuXLqV6e4) — ~2-hour masterclass covering the whole Arrays & Hashing topic in one sitting; good for Day 1–3.
  - [Blind 75 list, with video solutions](https://neetcode.io/practice/practice/blind75) — smaller, higher-signal subset if 9 days feels tight; every problem links a NeetCode video.
  - [NeetCode 150 full list](https://neetcode.io/practice/practice/neetcode150) — organized by topic in the exact order used in this plan (Arrays & Hashing → Two Pointers → Sliding Window → Binary Search → Graphs → DP).
- **CodeSignal's own practice arena** (inside codesignal.com, login required) — several sources independently recommend doing **at least 3 full timed practice GCAs directly on CodeSignal's platform** before the real thing, since it's the only way to rehearse the actual editor/UI under time pressure. This is why Days 7 and 8 of the plan are full mocks pulled from CodeSignal's own arena where possible.

## 4. How the research shaped the plan

- **Topic order** (Arrays → Strings → Hash Maps I/II → 2D Matrices → Graphs → Simulation) follows the NeetCode roadmap ordering, which is itself pattern-dependency-ordered (hashing underpins later graph/DP work), and matches the four focus areas the user specified.
- **Two full 70-minute mocks (Days 7 and 8)** were added because every source independently stressed that *timed, environment-realistic rehearsal* — not just untimed problem-solving — is what actually moves GCA scores, and community advice explicitly recommends 3+ timed CodeSignal-platform mocks pre-test. Given the 9-day window, 2 full mocks (Day 7, Day 8) plus daily timed drills was the balance struck.
- **"Always submit something on Q4"** is directly from the 2026 scoring-update finding (partial credit now counts) plus the Capital One Blind thread (TLE-but-logical Q4 attempt was reported sufficient to advance).
- **Day 9 taper with no new material** reflects standard spaced-repetition/interview-prep best practice (confirmed across multiple prep-guide sources): cramming new patterns the day before underperforms consolidating what's already been drilled.
- **DevOps-flavored framing** in each day (log/metric aggregation via hashmaps, service-dependency graphs via BFS/DFS, config-matrix bounds checking, deploy-rollout state machines via simulation, efficient I/O/string-building) was authored to bridge the generic DSA patterns to the Lead SWE DevOps JD's actual domain (`job_desc_capitalone_lead.txt`: Python scripting, distributed systems, Kubernetes/Terraform/AWS, build/deploy tooling) — not sourced externally, since no resource specifically targets DevOps-flavored CodeSignal prep.

## 5. Open questions / things to verify closer to test day

- Exact scoring scale (200–600 vs 300–850) is unconfirmed — conflicting secondary sources, no primary CodeSignal documentation found stating the current scale definitively. Doesn't change prep strategy either way.
- Whether Capital One's specific GCA instance is proctored (webcam/AI monitoring) wasn't confirmed in these sources — check the actual assessment invite email for proctoring requirements and add to the Day 9 logistics check.

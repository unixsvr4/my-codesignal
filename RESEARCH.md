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

## 4. Video & MOOC resources — full deep dive

First pass on this (in the initial plan) was shallow — one generic YouTube orientation video plus a link to NeetCode's channel homepage, with no mapping to specific days or specific problems. This second pass fixes that: every day in `README.md` now has a **Watch:** line pointing to a specific, verified video or a short ordered sequence of videos, not just a channel name.

**Confirmed first: there is no dedicated "CodeSignal GCA" video course.** Every search for GCA-specific walkthroughs surfaced only SEO/blog content repeating the same format facts (practicetestgeeks.com, lodely.com, allynerds.com, trycontrol.app, aceround.app — all previously logged in §1) plus one generic orientation video:
- [CodeSignal Test 2026: Technical Assessment Exam Prep Training Tips](https://www.youtube.com/watch?v=oVxS48BIlB4) — useful once, for UI/environment familiarity only, not algorithm content.
- CodeSignal itself publishes a "CodeSignal Interview Practice" playlist (`youtube.com/playlist?list=PL4pkVg0yPfAUteRzzNNIzp8d85G7P58WI`) — surfaced in search but its contents could not be verified (page fetch returned no readable content); worth a manual check but not relied on for this plan.

**Since no GCA-specific course exists, the substitute is pattern-based DSA video content**, chosen and mapped to the specific problems in each day of `README.md`:

| Day | Topic | Video(s) chosen | Why this one |
|---|---|---|---|
| 1 | Arrays fundamentals | [NeetCode 150 Ep.1: Arrays & Hashing Explained](https://www.youtube.com/watch?v=IiDuXLqV6e4) (~2 hrs) + [takeUforward L1: Intro to Sliding Window & 2 Pointers](https://www.youtube.com/watch?v=9kdHxplyl5I) | NeetCode is the cross-source consensus #1 channel for interview-pattern DSA prep (converging recommendation across analyticsinsight.net, placementpreparation.io, crackr.dev rankings); this specific episode bundles prefix sums + two-pointer basics in one sitting, matching Day 1's exact scope |
| 2 | Strings / sliding window | takeUforward's sliding-window lecture sequence: [L2](https://www.youtube.com/watch?v=pBWCOCS636U), [L5](https://www.youtube.com/watch?v=e3bs0uA1NhQ), [L12](https://www.youtube.com/watch?v=WJaij9ffOIY) | takeUforward (Striver, 1M+ subscribers) runs a lecture-numbered, difficulty-progressive playlist specifically for two-pointers/sliding-window — no other channel found offers this pattern as a standalone, ordered sequence |
| 3–4 | Hash maps I & II | [NeetCode 150 — Arrays & Hashing playlist](https://www.youtube.com/playlist?list=PL_97vI-C8EX87glwX2xcMfFZTCinDEm8n), individual videos for Two Sum, Top K Frequent, Subarray Sum Equals K, Longest Consecutive Sequence | Direct 1:1 match — every problem drilled on these two days has a corresponding, Python-first NeetCode video in this exact playlist |
| 5 | 2D matrices | No playlist found; individual NeetCode videos ("Rotate Image", "Spiral Matrix") searched by name | **Gap, logged honestly** — no channel bundles pure matrix-transform problems (rotate/spiral/transpose) into one dedicated playlist the way sliding-window or DP are covered |
| 6 | Graphs — BFS/DFS on grids | [Abdul Bari — Graph Traversals: BFS & DFS](https://www.youtube.com/watch?v=pcKY4hjDrxk) + [NeetCode — Walls and Gates, Multi-Source BFS (LC 286, Python)](https://www.youtube.com/watch?v=e69C6xhiSQE) | Abdul Bari's Algorithms playlist (84 videos, 37M+ views) is repeatedly cited as the strongest free source for algorithm *theory* specifically — pairing his conceptual BFS/DFS lecture with a Python-concrete NeetCode grid example covers both "why" and "how" |
| 7 | Simulation | No playlist found; individual videos ("NeetCode Game of Life", "NeetCode Spiral Matrix") searched by name | **Second gap, logged honestly** — "simulation" isn't a branded pattern category on any channel searched; it's a mindset (precise state management), not an algorithm family, so no dedicated course teaches it as such |
| 8 | Stack + 1D DP | takeUforward [L1: Intro to Stack and Queue](https://www.youtube.com/watch?v=tqQ5fTamIN4) + [L2: Check for Balanced Parentheses](https://www.youtube.com/watch?v=xwjS0iZhw4I); [Back To Back SWE — Dynamic Programming, Recursion, & Backtracking playlist](https://www.youtube.com/playlist?list=PLiQ766zSC5jM2OKVr8sooOuGgZkvnOCTI) (~6.5 hrs, 23 problems — watch only the Coin Change video) | takeUforward's stack/queue playlist (29 problems, 19 videos, released as a complete unit per the channel's own announcement) directly covers "balanced parentheses"; Back To Back SWE is independently and repeatedly recommended specifically for DP intuition (slower-paced, explains *why* the recurrence works, not just the code) — a good complement to NeetCode's faster pace |

**MOOC-format options** (full structured courses, not individual videos) were also researched, but flagged as **reference/backup, not part of the core sprint** — each is too time-heavy to fit a 9-day timeline against a 70-minute test:
- [freeCodeCamp — Data Structures and Algorithms in Python, Full Course for Beginners](https://www.youtube.com/playlist?list=PLZMhRXQu1Qu-hCM1eZOSu2KvtbOAWngQ8) (Aakash N S / Jovian, ~13 hrs) — the one MOOC-style option that's actually Python-native; best used as a single weekend deep-refresher, not daily drip content.
- [Princeton Algorithms Part I (Coursera)](https://www.coursera.org/learn/algorithms-part1) — free, self-paced, autograded, no certificate, widely regarded as rigorous — but Java-based and paced for multiple weeks, not 9 days.
- [MIT OCW 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — full free lecture videos, problem sets, real exams, no signup — academic depth well beyond what a 70-minute implementation-focused test requires; logged as a good resource if there's a *next* round (e.g. a follow-up technical interview) rather than for this assessment.

Sources for this section: [Best YouTube Channels for DSA 2026 - AnalyticsInsight](https://www.analyticsinsight.net/programming/top-youtube-channels-for-data-structures-and-algorithms-2026), [10 Best YouTube Channels for DSA - PlacementPreparation.io](https://www.placementpreparation.io/blog/best-youtube-channels-to-learn-data-structures-and-algorithms/), [50 Best Coding YouTube Channels 2026 - Crackr AI](https://www.crackr.dev/blog/best-coding-youtube-channels), [takeUforward home](https://takeuforward.org/home), [Abdul Bari — Grokipedia](https://grokipedia.com/page/Abdul_Bari_YouTuber), [8 Best DSA Courses 2026 - Boot.dev](https://www.boot.dev/blog/education/best-data-structures-algorithms-courses), [Class Central — freeCodeCamp DSA in Python](https://www.classcentral.com/course/freecodecamp-data-structures-and-algorithms-in-python-full-course-for-beginners-57034), [Class Central — Back To Back SWE DP course](https://www.classcentral.com/index.php/course/youtube-dynamic-programming-recursion-backtracking-511885).

## 4a. Python speed-tricks video (added on request, for the ~15-min/question pace)

The user specifically asked for a Python tips/tricks video — `defaultdict` vs. plain dict, etc. — to support hitting roughly 15 minutes per question. Found: **[NeetCode — "Python for Coding Interviews: Everything You Need to Know"](https://www.youtube.com/watch?v=0K_eZGS5NsU)**.

- This surfaced independently across two separate searches ("NeetCode python tricks for leetcode interviews video" and a direct search for the course name), and is corroborated by NeetCode's own site description (`neetcode.io`) of a "Python for Coding Interviews" course teaching "how to use all of the built-in data structures and algorithms in Python" — the same framing search results gave for this exact video.
- Direct transcript/description text could not be fetched (YouTube's page is JS-rendered and returned only footer/legal boilerplate to the fetch tool), so exact minute-by-minute content isn't independently verified from a primary transcript. Confidence is based on: (a) it's the official NeetCode channel — already the plan's most-cited, most cross-source-recommended source — publishing under a title that matches exactly what was asked for, and (b) multiple secondary sources (Educative.io, a DEV Community writeup, a LeetCode Discuss thread) independently describe the *general* Python-for-interviews toolkit (`Counter`, `defaultdict`, `deque`, `heapq`, `itertools`, `bisect`) as the standard content for this kind of video, which lines up with the video's stated scope.
- Added to `README.md` as a standalone "Python Speed Toolkit" section (placed right before the Standing Time-Management Protocol, since it's the mechanism for actually hitting the time-boxes) with a written cheat-sheet transcribed from that standard toolkit, so the plan doesn't depend on re-watching the video to recall it mid-week.
- This also prompted tightening the time-box numbers: the original Q1≤10/Q2≤20/Q3≤25/remaining≤15 split averaged 17.5 min/question; changed to Q1≤8/Q2≤15/Q3≤20/Q4≤22 (~65 min, leaving the existing 5-min review buffer), which averages closer to the requested ~15 min/question while still weighting harder questions more.
- **User-supplied addition**: [Tech With Tim — "10 Python One-Liners"](https://www.youtube.com/watch?v=rmenKCClYUs) (25.5K views, published 2026-02-26) — the user found and provided this one directly rather than it surfacing from search. Added alongside the NeetCode video in the Python Speed Toolkit section since it's the same category (compact, efficient Python idioms) and the same "watch before Day 1" placement.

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

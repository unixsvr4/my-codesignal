# Capital One CodeSignal GCA — 9-Day Prep Plan

**Role:** Lead Software Engineer, DevOps (Capital One) — see `job_desc_capitalone_lead.txt` in the parent repo
**Language:** Python 3
**Window:** Sat 2026-08-15 → Sun 2026-08-23 (9 days). **Hard deadline: assessment must be completed before 2026-08-24** (per Capital One's invite email — see Logistics section below).
**Format:** General Coding Assessment (GCA) — 70 minutes, 4 questions, all visible at once, any order, resubmit allowed (highest score kept), browser-only editor (no external IDE). **Digitally proctored**: camera, microphone, and full-screen share required for the entire session, plus a government-ID check. One sitting only, no pausing.

Sources and full research trail: see [`RESEARCH.md`](RESEARCH.md).

> Corrected 2026-08-15: the original draft of this plan mislabeled every weekday (it had Aug 15 as "Monday" — it's actually a Saturday). All day headers below are now verified against the real 2026 calendar. Deadline and proctoring details below are taken directly from Capital One's assessment-invite email, not inferred.

---

## The GCA Format, in One Table

| Q | Difficulty | Typical topic | Target time | Points if skipped |
|---|-----------|----------------|-------------|--------------------|
| 1 | Easy (warm-up) | Loops, basic string/array manipulation | ≤ 8 min | Costly — must be 100% and fast |
| 2 | Easy–Medium | Hash maps, two pointers, sliding window | ≤ 15 min | Costly — should be full solve |
| 3 | Medium | 2D matrix / grid traversal / graph (BFS/DFS) | ≤ 20 min | Partial credit matters — get *something* passing |
| 4 | Medium–Hard | Hashmap-optimization, DP, or harder graph | ≤ 22 min (remaining) | Partial credit now counts (2026 scoring update) — a partial/TLE solution is worth submitting |

CodeSignal now reports per-category proficiency (Developing / Intermediate / Advanced / Expert), not just a single number — so a clean sweep of Q1–Q3 plus a partial, *compiling* Q4 beats a messy attempt at all four.

**Pace target: ~15 minutes per question on average.** 8+15+20+22 = 65 minutes, leaving the standing 5-minute review buffer (see protocol below) inside the 70-minute window — this is deliberately tighter than a naive 17.5 min/question split, because Q1 should be reflexive (not 17 minutes) and that saved time gets reinvested into Q3/Q4 where it's actually needed. Hitting this pace depends on not hand-rolling boilerplate Python you don't need to — see the Python Speed Toolkit below.

**Golden rule for this whole plan:** speed and correctness on Q1–Q2 buys you the time budget to fight for partial credit on Q3–Q4. Never let a hard problem eat into Q1/Q2 time.

---

## Proctoring & Logistics (from Capital One's invite email)

- **Deadline:** assessment must be completed before **2026-08-24**. Given the email's own warning that some firewalled campus/office WiFi blocks the assessment site, **do not wait until the last possible hour** — plan to actually sit the test by end of Day 8 (Sat 08-22) or first thing Day 9 (Sun 08-23), leaving the rest of Day 9 / early Aug 24 as a technical-failure buffer, not part of the plan.
- **Fully digitally proctored:** camera, microphone, and **entire-screen share** (not just the browser tab — switching tabs/apps during the real test is visible in the recording) for the whole 70 minutes.
- **Identity check:** a face photo plus a government-issued photo ID (name + photo must be legible) is required before the timer starts. The 70-minute timer only begins *after* all setup/verification steps are complete — don't count setup time against your 70 minutes.
- **One sitting, no pausing** once started.
- **Hardware/software requirements:** a computer (no mobile devices), Chrome or Firefox up to date, ≥500 kb/s down/up internet, working webcam + mic, screen-share capability.
- **Account:** the CodeSignal account must use the *same email address* used on the Capital One application.
- **Explicitly prohibited during the real assessment:** "unauthorized resources, including generative AI or external assistance" — this restriction applies to the graded 70-minute session itself, not to this prep work. Close every AI tool, side monitor with notes, and extra browser tab before starting the real thing.
- **Environment:** a private room, nobody else entering the camera frame, notifications silenced.

---

## Officially-Confirmed Question Patterns (from CodeSignal's own examples + Capital One candidate reports)

CodeSignal's own engineering blog publishes real example questions **explicitly labeled by slot**, which sharpens the generic "Q1 easy → Q4 hard" guidance above into concrete patterns:

| Slot | Confirmed pattern (CodeSignal's own published example) | Maps to plan day |
|---|---|---|
| Q1 | Array manipulation with a fixed local-window transform (e.g. `b[i] = a[i-1] + a[i] + a[i+1]` for every index, out-of-bounds treated as 0) — the skill being tested is **boundary/edge-case handling**, not algorithmic difficulty | Day 1 |
| Q2 | String pattern matching — locate substrings matching a structural pattern (e.g. vowel/consonant shape) within a larger string | Day 2 |
| Q3 | **2D grid simulation with collision detection** — a Tetris-style "drop a shape onto a grid, detect collisions, clear complete rows" problem. This is matrix traversal *and* simulation combined, not a pure graph/BFS problem, though grid-BFS (e.g. shortest path through a maze) is reported as an alternate Q3 by other candidates | Day 5 + Day 7 (matrix day and simulation day both feed this) |
| Q4 | Hashmap/lookup-table optimization — e.g. count index pairs `(i, j)` where `nums[i] + nums[j]` equals a power of 2 (same "precompute a target set, single pass" shape as Two Sum, generalized) | Day 4 |

Independently, a Capital One–specific prep source lists these recurring problem types reported by candidates for this exact company track (treat as directional, not official — no primary Capital One source publishes its question bank): neighbor-sum array transform, group anagrams, largest rectangle in histogram (stack), shortest path in a binary maze (grid BFS), valid parentheses (stack), coin change (DP), level-order tree BFS, max-sum sliding window of fixed size k, two-pointer pair-sum on a sorted array, and most-frequent-character frequency analysis (hashmap). Two new problem types not otherwise in this plan — **valid parentheses (stack)** and **coin change (minimum-coins DP)** — are added as extra drills on Day 8's weak-area session below, since a stack or a basic 1D DP problem could plausibly appear as an alternate Q2/Q3/Q4 shape.

Full sourcing for this table: see `RESEARCH.md` §3.

---

## Video & MOOC Resources

Per-day links are inlined below (look for **Watch:** under each day). Quick reference:

| Channel/Course | Best for | Format |
|---|---|---|
| [NeetCode — Python for Coding Interviews](https://www.youtube.com/watch?v=0K_eZGS5NsU) | `defaultdict`/`Counter`/`deque`/`heapq`/`itertools` speed — watch before everything else | Free YouTube, single video, see Python Speed Toolkit section below |
| [Tech With Tim — 10 Python One-Liners](https://www.youtube.com/watch?v=rmenKCClYUs) | Compact, efficient one-liner idioms | Free YouTube, short, single video |
| [NeetCode](https://www.youtube.com/@NeetCode) | Arrays/hashing, Two Sum family, grid-BFS | Free YouTube, Python-first, per-problem videos |
| [takeUforward (Striver)](https://www.youtube.com/@takeUforward) | Sliding window/two pointers, stack/queue | Free YouTube, structured lecture-numbered playlists |
| [Abdul Bari](https://www.youtube.com/@abdul_bari) | Graph theory fundamentals (BFS/DFS concepts) | Free YouTube, language-agnostic theory |
| [Back To Back SWE](https://www.youtube.com/c/BackToBackSWE) | Dynamic programming intuition | Free YouTube, slower-paced "why," not just code |

**Two real gaps found, not papered over:** no dedicated video series exists for pure matrix-transform problems (Day 5) or for "simulation" as a pattern (Day 7) — those two days' Watch notes point to individual NeetCode videos instead of a playlist. There is also no dedicated CodeSignal-GCA-specific video course; generic pattern-based DSA content is the best available substitute, since GCA draws from the same problem-pattern space as standard interview prep.

**MOOC options, for reference/backup only (not part of the core 9-day sprint — too time-heavy relative to the format):**
- [freeCodeCamp — Data Structures and Algorithms in Python, Full Course for Beginners](https://www.youtube.com/playlist?list=PLZMhRXQu1Qu-hCM1eZOSu2KvtbOAWngQ8) (~13 hrs, Python-native) — best fit if a full weekend refresher is wanted instead of daily drip-feed; too long to insert into any single day of this plan.
- [Princeton Algorithms Part I (Coursera, free)](https://www.coursera.org/learn/algorithms-part1) — rigorous, free, autograded, no certificate — but Java-based and structured for a multi-week pace, not a 9-day sprint. Good post-assessment deepening if there's a next round.
- [MIT OCW 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — full free lecture videos + problem sets, academic depth. Same caveat: reference material for later, not sprint material now.

Full sourcing and rationale for every pick above: `RESEARCH.md` §4.

---

## Python Speed Toolkit (watch this first, before Day 1)

**Watch:** [NeetCode — Python for Coding Interviews: Everything You Need to Know](https://www.youtube.com/watch?v=0K_eZGS5NsU) + [Tech With Tim — 10 Python One-Liners](https://www.youtube.com/watch?v=rmenKCClYUs) (short, Feb 2026 — ten small Python snippets for writing more efficient code faster). These are the two videos in the whole plan to front-load before anything else — the ~15-min/question pace above is only achievable if you're not hand-rolling code Python already gives you for free. Every minute spent manually writing what `Counter` or `defaultdict` does for you is a minute stolen from Q3/Q4.

Cheat-sheet version, so it's in this file even without rewatching:

| Instead of… | Use… | Why it's faster under a clock |
|---|---|---|
| `if key not in d: d[key] = 0` then `d[key] += 1` | `from collections import defaultdict; d = defaultdict(int); d[key] += 1` | No existence check, no KeyError, one line instead of three |
| Manually counting frequencies in a loop | `from collections import Counter; Counter(items)` — supports `.most_common(k)` directly | Turns a whole frequency-counting block into one line, and `most_common` replaces a manual sort-by-frequency |
| `list.pop(0)` for a queue | `from collections import deque; q = deque(); q.popleft()` | `list.pop(0)` is O(n); `deque` is O(1) — the difference between passing and TLE-ing a BFS question |
| Hand-written min-heap / manually re-sorting for "top k" | `import heapq; heapq.heappush/heappop`, or `heapq.nlargest(k, data)` / `heapq.nsmallest(k, data)` | Direct top-k without writing or maintaining a heap by hand |
| Nested loops to find pairs/products across sequences | `import itertools; itertools.product(...)`, `itertools.combinations(...)` | Replaces manual nested-loop boilerplate with a single readable call |
| String concatenation in a loop (`result += s`) | Build a list, then `''.join(list_of_parts)` | O(n) instead of O(n²) — a real TLE trap, not just style |
| `sorted(data)` then manually reading off min/max/comparisons | `sorted(data, key=lambda x: (...))` with a tuple key, or `min()`/`max()` with `key=` | One sort call handles multi-criteria ordering instead of a custom comparator loop |
| Manual index-tracking in a `for i in range(len(x))` loop when you need both index and value | `for i, val in enumerate(x):` | Fewer bugs, faster to type, same speed |
| Reading input with repeated `input()` calls and manual splitting/casting | `nums = list(map(int, input().split()))` | One line instead of a manual parse loop — matters when I/O boilerplate eats into your time-box |
| `set(list1) & set(list2)` written out as a manual loop-and-check | Just use `&` (intersection), `|` (union), `-` (difference) directly on `set` objects | Set algebra operators replace manual membership-loop code entirely |

None of this changes *what* algorithm you use — it only cuts the minutes spent typing boilerplate the standard library already solved. That reclaimed time is what makes the ≤8/≤15/≤20/≤22 time-boxes above realistic instead of aspirational.

---

## Standing Time-Management Protocol (use every timed rep, every day)

1. **First 3 minutes:** read all 4 prompts once, note which look like straight implementation (Q1/Q2 territory) vs. which need a real algorithm (Q3/Q4). Do NOT start coding yet.
2. **Attack in perceived-difficulty order, not printed order.** If Q2 reads easier than Q1 for you, do it first — CodeSignal doesn't penalize order.
3. **Hard time-box:** Q1 ≤ 8 min, Q2 ≤ 15 min, Q3 ≤ 20 min, Q4 gets whatever's left (≈22 min if the first three held). That's a ~15-minute-per-question average, front-loaded so Q1's easy minutes get banked for Q3/Q4. Set a phone timer per question — do not trust the on-screen clock alone.
4. **Submit early, submit often.** CodeSignal keeps your best submission per question — get a brute-force/partial solution submitted on Q3/Q4 within the first 10 minutes of working that question, *then* optimize. Never leave a question with zero submission.
5. **If truly stuck at the time-box limit:** write the brute-force version even if it's O(n²)/TLE-risk, submit it, and move on. A submitted O(n²) beats an unsubmitted O(n).
6. **Last 5 minutes of the exam:** stop writing new code. Re-read Q1/Q2 for off-by-one and edge cases (empty input, single element, duplicates) — these are the cheapest points on the board.

---

## Day-by-Day Schedule

### Day 1 — Sat 2026-08-15: Format Recon + Arrays Fundamentals
**Concepts:** GCA rules/UI (no external IDE, per-question timer discipline), array traversal, prefix sums, in-place mutation, two-pointer basics.

**Watch:** Start with the [Python Speed Toolkit](#python-speed-toolkit-watch-this-first-before-day-1) video above if you haven't yet — everything else this week goes faster once `defaultdict`/`Counter`/`deque`/`heapq` are reflexive. Then [NeetCode 150 Ep.1: Arrays & Hashing Explained](https://www.youtube.com/watch?v=IiDuXLqV6e4) (~2 hrs — covers prefix sums, two-pointer basics, and hashing foundations in one sitting) + [takeUforward L1: Introduction to Sliding Window and 2 Pointers — Templates & Patterns](https://www.youtube.com/watch?v=9kdHxplyl5I) (short, sets up the two-pointer template used in Practice 2).

**Practice 1 — Running Sum / Prefix Sum**
Pattern: precompute cumulative sums so range-sum queries are O(1) instead of O(n) each.
```python
def prefix_sums(nums):
    out = [0] * len(nums)
    running = 0
    for i, n in enumerate(nums):
        running += n
        out[i] = running
    return out
# range_sum(l, r) = prefix[r] - prefix[l-1] (or prefix[r] if l == 0)
```

**Practice 2 — Two-Pointer: Remove Duplicates In-Place**
Pattern: slow/fast pointer to compact an array without extra memory — this exact pattern shows up disguised as "clean up this log stream" in DevOps-flavored prompts.
```python
def dedupe_sorted(nums):
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1  # new length
```

**Bonus — confirmed Q1 pattern (local-window array transform):** CodeSignal's own published example question is exactly this shape — for every index, combine a fixed set of neighboring values, treating out-of-bounds as 0. The whole test is whether you handle the edges cleanly without a crash.
```python
def neighbor_sum(a):
    n = len(a)
    b = [0] * n
    for i in range(n):
        left = a[i - 1] if i - 1 >= 0 else 0
        right = a[i + 1] if i + 1 < n else 0
        b[i] = left + a[i] + right
    return b
```

**Time management:** Do one cold, untimed problem to shake off rust, then redo both with a 10-minute cap each.

**DevOps-flavored hygiene:** Practice reading input the way GCA gives it — a flat list/string, not a file. Get comfortable with `input()`/`sys.stdin` parsing so you never burn time on I/O plumbing during the real test. Prefer in-place mutation and O(1) extra memory where possible — the assessment environment has real memory/time limits, same instinct as tuning a log-processing script.

---

### Day 2 — Sun 2026-08-16: Strings
**Concepts:** sliding window, character frequency counting, string-to-string comparison (anagrams), building strings efficiently (avoid O(n²) concatenation).

**Watch:** takeUforward's "2 Pointers and Sliding Window" playlist, in this order — [L2: Maximum Points You Can Obtain from Cards](https://www.youtube.com/watch?v=pBWCOCS636U), [L5: Fruit Into Baskets](https://www.youtube.com/watch?v=e3bs0uA1NhQ), [L12: Minimum Window Substring](https://www.youtube.com/watch?v=WJaij9ffOIY). Deliberately progressive difficulty within one sitting — this is the strongest structured video ramp found for the sliding-window pattern specifically.

**Practice 1 — Longest Substring Without Repeating Characters**
Pattern: sliding window with a set/dict tracking the current window's contents.
```python
def longest_unique_substring(s):
    seen = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        best = max(best, right - left + 1)
    return best
```

**Practice 2 — Valid Anagram / Group Anagrams**
Pattern: canonical key (sorted tuple or 26-length count vector) as a hashmap key.
```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        key = tuple(sorted(w))
        groups[key].append(w)
    return list(groups.values())
```

**Bonus — confirmed Q2 pattern (structural substring matching):** CodeSignal's own example has this shape — scan a string for substrings matching a structural pattern (their example: a specific vowel/consonant shape), not an exact-text match. Sliding window + a per-character classifier function is the go-to.
```python
def is_vowel(ch):
    return ch.lower() in "aeiou"

def count_matching_windows(s, pattern_len, shape_fn):
    # shape_fn(window) -> bool, e.g. "first char vowel, rest consonant"
    count = 0
    for i in range(len(s) - pattern_len + 1):
        if shape_fn(s[i:i + pattern_len]):
            count += 1
    return count
```

**Time management:** Q1-difficulty string problems (reverse, palindrome check) should take under 5 minutes flat — drill until they're reflexive, not reasoned-through.

**DevOps-flavored hygiene:** Build strings with `''.join(list_of_parts)`, never `+=` in a loop — O(n²) string concatenation is a real production anti-pattern and a real GCA TLE trap on log-line-building questions.

---

### Day 3 — Mon 2026-08-17: Hash Maps I (Counting & Lookup)
**Concepts:** frequency dictionaries, complement lookups (two-sum family), `Counter`, `defaultdict`, using a set for O(1) membership.

**Watch:** [NeetCode 150 — Arrays & Hashing playlist](https://www.youtube.com/playlist?list=PL_97vI-C8EX87glwX2xcMfFZTCinDEm8n) — has a dedicated, Python-first video for both of today's problems (Two Sum, Top K Frequent Elements). Watch just those two videos rather than the whole playlist if short on time.

**Practice 1 — Two Sum**
Pattern: single pass, store `value -> index` seen so far, check for the complement before inserting.
```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i
    return []
```

**Practice 2 — Top K Frequent Elements**
Pattern: `Counter` + `heapq.nlargest`, or bucket sort by frequency for O(n) when k is close to n.
```python
from collections import Counter
import heapq

def top_k_frequent(nums, k):
    counts = Counter(nums)
    return heapq.nlargest(k, counts.keys(), key=counts.get)
```

**Time management:** Time yourself doing Two Sum from a blank editor in under 4 minutes. If you're still translating the brute-force O(n²) idea into the hashmap version in your head during the exam, you're not ready — it must be automatic.

**DevOps-flavored hygiene:** This is the day-to-day shape of log/metric aggregation (count error codes, group by host, tally status codes). Frame every hashmap drill today as "aggregate this stream of records by key" — it's the same code you'd write against a CSV of deploy events.

---

### Day 4 — Tue 2026-08-18: Hash Maps II — The Q4 Optimization Pattern
**Concepts:** turning an O(n²) brute-force pairwise/subarray scan into O(n) with a hashmap of running state (running sum → count, or running XOR, or seen-prefix). This is the exact shape Capital One's Q4 tends to take.

**Watch:** Same [NeetCode Arrays & Hashing playlist](https://www.youtube.com/playlist?list=PL_97vI-C8EX87glwX2xcMfFZTCinDEm8n) as Day 3 — find the Subarray Sum Equals K and Longest Consecutive Sequence videos specifically. If the running-prefix-sum trick doesn't click from the video alone, the [Back To Back SWE](https://www.youtube.com/c/BackToBackSWE) channel is the recommended fallback — it's slower-paced and leans harder on *why* the trick works, not just the code.

**Practice 1 — Subarray Sum Equals K**
Pattern: running prefix sum + hashmap counting how many times each prefix sum has occurred.
```python
from collections import defaultdict

def subarray_sum_equals_k(nums, k):
    count = 0
    running = 0
    seen = defaultdict(int)
    seen[0] = 1
    for n in nums:
        running += n
        count += seen[running - k]
        seen[running] += 1
    return count
```

**Practice 2 — Longest Consecutive Sequence**
Pattern: put everything in a set, only start counting a run from a number whose `n-1` is NOT in the set — keeps it O(n) instead of O(n log n) sort-based.
```python
def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:  # start of a run
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)
    return best
```

**Bonus — confirmed Q4 pattern (pairs summing to a power of 2):** CodeSignal's own example is a Two-Sum generalization: count index pairs `(i, j)`, `i <= j`, where `nums[i] + nums[j]` equals *any* power of 2 — precompute the small set of reachable powers of 2, then for each number look up how many prior numbers complete it for each power.
```python
from collections import defaultdict

def count_power_of_two_pairs(nums):
    max_sum = 2 * max(nums, default=0)
    powers = [1 << k for k in range(max_sum.bit_length() + 1)]
    seen = defaultdict(int)
    count = 0
    for n in nums:
        for p in powers:
            count += seen[p - n]
        seen[n] += 1
    return count
```

**Time management:** This is your hardest-pattern day — budget 25 minutes per problem including a first wrong/brute-force attempt. The goal isn't speed yet, it's recognizing "O(n²) pairwise/subarray scan → can a hashmap remember something to make this one pass?"

**DevOps-flavored hygiene:** Same pattern as "how many time windows had cumulative error count exceeding threshold X" — a running-total + hashmap is the standard efficient way to scan a metrics/log stream once instead of re-summing windows repeatedly.

---

### Day 5 — Wed 2026-08-19: 2D Matrices
**Concepts:** row/col traversal, in-place transform (rotate/transpose), boundary tracking (spiral), matrix-as-grid setup for tomorrow's graph work.

**Watch:** No single strong playlist was found dedicated to matrix-only problems (this is the one gap in an otherwise well-covered video plan — see `RESEARCH.md` §4). Search "NeetCode Rotate Image" and "NeetCode Spiral Matrix" directly on YouTube — both exist as short, individual NeetCode videos, just not bundled into one playlist.

**Practice 1 — Rotate Image (In-Place 90°)**
Pattern: transpose then reverse each row (or reverse-then-transpose) — avoids allocating a second matrix.
```python
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
```

**Practice 2 — Spiral Matrix Traversal**
Pattern: four shrinking boundaries (top/bottom/left/right), walk each edge, then contract.
```python
def spiral_order(matrix):
    res = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        res += [matrix[top][c] for c in range(left, right + 1)]
        top += 1
        res += [matrix[r][right] for r in range(top, bottom + 1)]
        right -= 1
        if top <= bottom:
            res += [matrix[bottom][c] for c in range(right, left - 1, -1)]
            bottom -= 1
        if left <= right:
            res += [matrix[r][left] for r in range(bottom, top - 1, -1)]
            left += 1
    return res
```

**Time management:** Matrix problems eat time on index bugs, not logic bugs. Practice writing `rows, cols = len(grid), len(grid[0])` and a `directions = [(0,1),(0,-1),(1,0),(-1,0)]` tuple as muscle memory before touching the core loop.

**DevOps-flavored hygiene:** Treat the grid as a config table (think: a matrix of hosts × availability zones, or a permission matrix). Bounds-checking every index access (`0 <= r < rows and 0 <= c < cols`) is the same discipline as validating array indices before touching production config — sloppy bounds checks are the #1 GCA crash cause on matrix questions.

---

### Day 6 — Thu 2026-08-20: Graphs — BFS/DFS on Grids
**Concepts:** grid-as-graph (each cell is a node, 4-directional edges), BFS for shortest path / levels, DFS or flood-fill for connected components, visited-set discipline.

**Watch:** [Abdul Bari — Graph Traversals: BFS & DFS](https://www.youtube.com/watch?v=pcKY4hjDrxk) for the conceptual foundation first (language-agnostic, widely regarded as the clearest theory explanation available free) — then [NeetCode: Walls and Gates — Multi-Source BFS (LeetCode 286, Python)](https://www.youtube.com/watch?v=e69C6xhiSQE) for a direct Python grid-BFS worked example.

**Practice 1 — Number of Islands (Connected Components)**
Pattern: DFS/BFS flood-fill from every unvisited land cell, marking visited in-place or via a `visited` set.
```python
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    visited = set()

    def bfs(r, c):
        from collections import deque
        q = deque([(r, c)])
        visited.add((r, c))
        while q:
            row, col = q.popleft()
            for dr, dc in ((0,1),(0,-1),(1,0),(-1,0)):
                nr, nc = row + dr, col + dc
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] == '1' and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    q.append((nr, nc))

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                bfs(r, c)
                islands += 1
    return islands
```

**Practice 2 — Shortest Path in Binary Matrix (BFS Levels)**
Pattern: BFS with a level/distance counter — first time you reach the target is guaranteed shortest in an unweighted grid.
```python
from collections import deque

def shortest_path(grid):
    n = len(grid)
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:
        return -1
    q = deque([(0, 0, 1)])
    visited = {(0, 0)}
    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    while q:
        r, c, dist = q.popleft()
        if (r, c) == (n-1, n-1):
            return dist
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if (0 <= nr < n and 0 <= nc < n
                    and grid[nr][nc] == 0 and (nr, nc) not in visited):
                visited.add((nr, nc))
                q.append((nr, nc, dist + 1))
    return -1
```

**Time management:** This is a Q3-shaped day. Practice writing the BFS skeleton (queue init, visited set, directions tuple, pop-explore-push loop) from memory in under 3 minutes so the *logic* gets all the remaining time.

**DevOps-flavored hygiene:** This is literally service-dependency-graph or network-topology traversal — "how many isolated clusters of hosts" (islands) or "shortest hop count between two nodes" (BFS levels) map directly onto infra graph problems. Use `collections.deque`, never a plain list as a queue — `list.pop(0)` is O(n) and will cause real TLEs on larger grids.

---

### Day 7 — Fri 2026-08-21: Simulation + Full Mock GCA #1
**Concepts:** simulation = literally executing the rules step by step (robot movement, game-of-life-style state updates, parsing-and-applying a sequence of instructions). No clever algorithm needed — the skill is precise, bug-free state management.

**Watch:** This is the other real gap — "simulation" isn't a branded YouTube category the way sliding-window or DP are, because it's a mindset (careful state management) more than an algorithm. No dedicated playlist recommendation; instead search "NeetCode Game of Life" and "NeetCode Spiral Matrix" individually for worked Python examples of the snapshot-then-apply discipline described in Practice 2 below.

**Practice 1 — Spiral/Robot Movement Simulation**
Pattern: maintain `(row, col, direction)` state, apply each instruction, handle wraparound/bounds/obstacles exactly as specified.
```python
def simulate_robot(commands, obstacles):
    dirs = [(-1,0),(0,1),(1,0),(0,-1)]  # N, E, S, W
    d = 0
    r = c = 0
    obstacle_set = set(map(tuple, obstacles))
    best = 0
    for cmd in commands:
        if cmd == -2:      # turn left
            d = (d - 1) % 4
        elif cmd == -1:    # turn right
            d = (d + 1) % 4
        else:
            for _ in range(cmd):
                nr, nc = r + dirs[d][0], c + dirs[d][1]
                if (nr, nc) in obstacle_set:
                    break
                r, c = nr, nc
                best = max(best, r*r + c*c)
    return best
```

**Practice 2 — Game of Life (State Update Simulation)**
Pattern: compute all next-states from the *current* snapshot before mutating anything (or encode old+new state in the same cell with extra bits) — the classic simulation bug is updating cells in place and reading already-updated neighbors.
```python
def game_of_life(board):
    rows, cols = len(board), len(board[0])
    def live_neighbors(r, c):
        count = 0
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in (1, 2):
                    count += 1
        return count

    for r in range(rows):
        for c in range(cols):
            n = live_neighbors(r, c)
            if board[r][c] == 1 and (n < 2 or n > 3):
                board[r][c] = 2   # live -> dead, mark as "was live"
            elif board[r][c] == 0 and n == 3:
                board[r][c] = 3   # dead -> live, mark as "was dead"
    for r in range(rows):
        for c in range(cols):
            board[r][c] = 1 if board[r][c] in (1, 3) else 0
```

**Bonus — confirmed Q3 pattern (grid simulation with collision detection):** CodeSignal's own published example for this slot is a Tetris-style "drop a shape onto a grid, detect collisions against filled cells/walls, clear completed rows" problem — matrix traversal *and* simulation combined, not a pure BFS/graph problem (grid-BFS, as drilled Day 6, is the reported alternate shape for this slot). The core skill is per-step collision checking before committing a move.
```python
def can_place(grid, shape_cells, offset_r, offset_c):
    rows, cols = len(grid), len(grid[0])
    for dr, dc in shape_cells:
        r, c = offset_r + dr, offset_c + dc
        if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] == 1:
            return False  # out of bounds or collides with a filled cell
    return True

def clear_full_rows(grid):
    cols = len(grid[0])
    kept = [row for row in grid if not all(row)]
    cleared = len(grid) - len(kept)
    return [[0] * cols for _ in range(cleared)] + kept
```

**Full Mock GCA #1 (today):** Pick 4 unseen problems (1 easy array/string, 1 easy-medium hashmap, 1 medium matrix/graph/simulation, 1 medium-hard hashmap or DP) from CodeSignal's practice arena or LeetCode. Set a real 70-minute timer, no notes, no pausing. Afterward, spend 20 minutes reviewing every wrong/slow answer and log it (see `progress-log.md`, created after today's mock). **Logistics reminder:** the real proctored assessment must be completed before 2026-08-24 — plan to actually sit it by end of Day 8 or early Day 9, not on the deadline day itself (see Proctoring & Logistics above).

**DevOps-flavored hygiene:** Simulation bugs are exactly production state-machine bugs (deploy pipeline stuck between states, rollout half-applied). Snapshot-then-apply (compute all changes from a consistent read, then write) is the same principle as atomic config rollout vs. read-modify-write races.

---

### Day 8 — Sat 2026-08-22: Weak-Area Drills + Stack/DP Coverage + Full Mock GCA #2
**Concepts:** Whatever your Day 7 mock exposed as weakest — spend the first 60 minutes drilling *only* that category (re-read the relevant section above, do 2–3 fresh problems in it). Then 30 minutes covering two patterns not otherwise in this plan but reported as recurring in Capital One's candidate pool: **stack (balanced-brackets family)** and **basic 1D DP**. Do not review everything evenly; concentrate force where the mock showed the gap.

**Watch:** takeUforward [L1: Introduction to Stack and Queue](https://www.youtube.com/watch?v=tqQ5fTamIN4) + [L2: Check for Balanced Parentheses](https://www.youtube.com/watch?v=xwjS0iZhw4I) for the stack half. For DP, [Back To Back SWE — Dynamic Programming, Recursion, & Backtracking playlist](https://www.youtube.com/playlist?list=PLiQ766zSC5jM2OKVr8sooOuGgZkvnOCTI) (~6.5 hrs / 23 problems total — just watch the Coin Change video, not the whole thing, given today's time budget).

**Practice 1 — Valid Parentheses (stack)**
Pattern: push opening brackets, on a closing bracket check the stack top matches; empty stack at the end = balanced.
```python
def is_valid(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
```

**Practice 2 — Coin Change (min coins, 1D DP)**
Pattern: `dp[amount]` = min coins to make `amount`, built bottom-up from `dp[0] = 0`.
```python
def coin_change(coins, amount):
    dp = [0] + [float('inf')] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```

**Full Mock GCA #2 (today):** Same protocol as Day 7 — fresh 4 problems, real 70-minute timer. Compare your score/timing against Mock #1. You should be faster on Q1/Q2 and have a submitted (even if partial) Q4 this time. **If your schedule allows, this is the recommended day to sit the actual proctored assessment** — it leaves Day 9 and part of the deadline-day morning as a pure contingency buffer per the Logistics section above.

**Time management:** By now the standing protocol (read-all-first, time-box per question, submit-early-then-optimize) should need zero conscious thought. If you're still deciding order or checking the clock every 2 minutes, that itself is the thing to fix today.

**DevOps-flavored hygiene:** Before each mock, write one clean line of input-parsing boilerplate you can reuse (`nums = list(map(int, line.split()))` etc.) so you're not reinventing I/O under time pressure — the same "keep a snippets file" discipline as a runbook of common one-liners.

---

### Day 9 — Sun 2026-08-23: Taper — Pattern Recall + Logistics (or Assessment Day if not yet taken)
**Concepts:** No new material. Today is spaced-repetition recall, not learning. Re-read your `progress-log.md` from Days 7–8, skim (don't re-solve) the code snippets in this file for every pattern, and verbally talk through each one's logic in under 60 seconds. **This is also the last safe day to sit the actual assessment** — the hard deadline is before 2026-08-24, and Capital One's own email warns some networks block the assessment site, so don't push this to the literal last hour.

**Practice 1 — Speed-drill:** Re-solve one Q1-tier problem (array/string) and one Q2-tier problem (hashmap) from scratch, both under a combined 15-minute cap, purely to confirm reflexes are sharp — not to learn anything new.

**Practice 2 — Pattern flashcards:** For each of the 8 patterns covered this week (prefix sum, sliding window, hashmap-complement, hashmap-running-state, matrix traversal, BFS/DFS grid, grid-simulation-with-collision, stack/DP), write the one-sentence trigger ("seen X in the problem → reach for Y") from memory without looking.

**Time management:** Do a final dry run of the *environment*, not the algorithms — this list is now taken directly from Capital One's proctoring requirements, not generic advice:
- Computer (not mobile), Chrome or Firefox updated, internet ≥500 kb/s down/up
- Webcam and mic working, full-screen-share tested (proctoring captures the *entire* screen, not just the browser tab)
- Government-issued photo ID on hand, legible, not expired
- Private room, door closed, nobody will walk into frame, notifications silenced on every device
- Close every AI tool, notes app, and extra browser tab/monitor before starting — generative AI and external assistance are explicitly prohibited during the graded session
- CodeSignal account registered under the same email used on the Capital One application
- Know the exact link (from the invite email — personal/single-use, don't forward it), and confirm you're not on a firewalled campus/office network that could block the assessment site
- Remember the 70-minute timer starts only after ID/setup verification completes, so budget extra time before the "real" clock starts

**DevOps-flavored hygiene:** Treat today like a pre-deploy checklist, not more dev work — verify the environment, don't ship new code. Get normal sleep; a rested Q1/Q2 is worth more than a marginal extra pattern crammed at 11pm.

---

## Pattern Cheat-Sheet (for Day 9 recall)

| Trigger phrase in the prompt | Reach for |
|---|---|
| "contiguous subarray/substring", "window" | Sliding window (two pointers) |
| "pairs that sum to", "have I seen this before" | Hashmap complement lookup |
| "count subarrays with sum/property X" | Running total + hashmap of counts |
| "range sum query", repeated sum over ranges | Prefix sums |
| "rotate/transpose/spiral" over a grid | In-place matrix transform, boundary tracking |
| "connected regions", "islands", "clusters" | DFS/BFS flood-fill, visited set |
| "shortest path", "minimum steps", unweighted grid | BFS with a level/distance counter |
| "simulate", "apply these instructions in order" | State machine: snapshot → apply → don't read stale-vs-fresh state incorrectly |
| "drop/place a shape onto a grid", "collision", "clear a completed row/line" | Grid simulation: bounds+occupancy check before committing, then sweep full rows |
| "balanced", "matching brackets/parentheses/tags" | Stack: push openers, pop-and-match on closers |
| "minimum number of coins/steps to reach amount X" | 1D DP: build `dp[0..target]` bottom-up from a base case |

## Repo Contents

- `README.md` — this file, the day-by-day plan
- `RESEARCH.md` — sources, format research, Capital-One-specific findings, video/course links

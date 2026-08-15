# Capital One CodeSignal GCA — 9-Day Prep Plan

**Role:** Lead Software Engineer, DevOps (Capital One) — see `job_desc_capitalone_lead.txt` in the parent repo
**Language:** Python 3
**Window:** 2026-08-15 → 2026-08-23 (9 days)
**Format:** General Coding Assessment (GCA) — 70 minutes, 4 questions, all visible at once, any order, resubmit allowed (highest score kept), browser-only editor (no external IDE)

Sources and full research trail: see [`RESEARCH.md`](RESEARCH.md).

---

## The GCA Format, in One Table

| Q | Difficulty | Typical topic | Target time | Points if skipped |
|---|-----------|----------------|-------------|--------------------|
| 1 | Easy (warm-up) | Loops, basic string/array manipulation | 5–10 min | Costly — must be 100% and fast |
| 2 | Easy–Medium | Hash maps, two pointers, sliding window | 15–20 min | Costly — should be full solve |
| 3 | Medium | 2D matrix / grid traversal / graph (BFS/DFS) | 20–25 min | Partial credit matters — get *something* passing |
| 4 | Medium–Hard | Hashmap-optimization, DP, or harder graph | remaining time | Partial credit now counts (2026 scoring update) — a partial/TLE solution is worth submitting |

CodeSignal now reports per-category proficiency (Developing / Intermediate / Advanced / Expert), not just a single number — so a clean sweep of Q1–Q3 plus a partial, *compiling* Q4 beats a messy attempt at all four.

**Golden rule for this whole plan:** speed and correctness on Q1–Q2 buys you the time budget to fight for partial credit on Q3–Q4. Never let a hard problem eat into Q1/Q2 time.

---

## Standing Time-Management Protocol (use every timed rep, every day)

1. **First 3 minutes:** read all 4 prompts once, note which look like straight implementation (Q1/Q2 territory) vs. which need a real algorithm (Q3/Q4). Do NOT start coding yet.
2. **Attack in perceived-difficulty order, not printed order.** If Q2 reads easier than Q1 for you, do it first — CodeSignal doesn't penalize order.
3. **Hard time-box:** Q1 ≤ 10 min, Q2 ≤ 20 min, Q3 ≤ 25 min, remaining ≤ 15 min on Q4. Set a phone timer per question — do not trust the on-screen clock alone.
4. **Submit early, submit often.** CodeSignal keeps your best submission per question — get a brute-force/partial solution submitted on Q3/Q4 within the first 10 minutes of working that question, *then* optimize. Never leave a question with zero submission.
5. **If truly stuck at the time-box limit:** write the brute-force version even if it's O(n²)/TLE-risk, submit it, and move on. A submitted O(n²) beats an unsubmitted O(n).
6. **Last 5 minutes of the exam:** stop writing new code. Re-read Q1/Q2 for off-by-one and edge cases (empty input, single element, duplicates) — these are the cheapest points on the board.

---

## Day-by-Day Schedule

### Day 1 — Mon 2026-08-15: Format Recon + Arrays Fundamentals
**Concepts:** GCA rules/UI (no external IDE, per-question timer discipline), array traversal, prefix sums, in-place mutation, two-pointer basics.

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

**Time management:** Do one cold, untimed problem to shake off rust, then redo both with a 10-minute cap each.

**DevOps-flavored hygiene:** Practice reading input the way GCA gives it — a flat list/string, not a file. Get comfortable with `input()`/`sys.stdin` parsing so you never burn time on I/O plumbing during the real test. Prefer in-place mutation and O(1) extra memory where possible — the assessment environment has real memory/time limits, same instinct as tuning a log-processing script.

---

### Day 2 — Tue 2026-08-16: Strings
**Concepts:** sliding window, character frequency counting, string-to-string comparison (anagrams), building strings efficiently (avoid O(n²) concatenation).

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

**Time management:** Q1-difficulty string problems (reverse, palindrome check) should take under 5 minutes flat — drill until they're reflexive, not reasoned-through.

**DevOps-flavored hygiene:** Build strings with `''.join(list_of_parts)`, never `+=` in a loop — O(n²) string concatenation is a real production anti-pattern and a real GCA TLE trap on log-line-building questions.

---

### Day 3 — Wed 2026-08-17: Hash Maps I (Counting & Lookup)
**Concepts:** frequency dictionaries, complement lookups (two-sum family), `Counter`, `defaultdict`, using a set for O(1) membership.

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

### Day 4 — Thu 2026-08-18: Hash Maps II — The Q4 Optimization Pattern
**Concepts:** turning an O(n²) brute-force pairwise/subarray scan into O(n) with a hashmap of running state (running sum → count, or running XOR, or seen-prefix). This is the exact shape Capital One's Q4 tends to take.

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

**Time management:** This is your hardest-pattern day — budget 25 minutes per problem including a first wrong/brute-force attempt. The goal isn't speed yet, it's recognizing "O(n²) pairwise/subarray scan → can a hashmap remember something to make this one pass?"

**DevOps-flavored hygiene:** Same pattern as "how many time windows had cumulative error count exceeding threshold X" — a running-total + hashmap is the standard efficient way to scan a metrics/log stream once instead of re-summing windows repeatedly.

---

### Day 5 — Fri 2026-08-19: 2D Matrices
**Concepts:** row/col traversal, in-place transform (rotate/transpose), boundary tracking (spiral), matrix-as-grid setup for tomorrow's graph work.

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

### Day 6 — Sat 2026-08-20: Graphs — BFS/DFS on Grids
**Concepts:** grid-as-graph (each cell is a node, 4-directional edges), BFS for shortest path / levels, DFS or flood-fill for connected components, visited-set discipline.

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

### Day 7 — Sun 2026-08-21: Simulation + Full Mock GCA #1
**Concepts:** simulation = literally executing the rules step by step (robot movement, game-of-life-style state updates, parsing-and-applying a sequence of instructions). No clever algorithm needed — the skill is precise, bug-free state management.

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

**Full Mock GCA #1 (today):** Pick 4 unseen problems (1 easy array/string, 1 easy-medium hashmap, 1 medium matrix/graph, 1 medium-hard hashmap or DP) from CodeSignal's practice arena or LeetCode. Set a real 70-minute timer, no notes, no pausing. Afterward, spend 20 minutes reviewing every wrong/slow answer and log it (see `progress-log.md`, created after today's mock).

**DevOps-flavored hygiene:** Simulation bugs are exactly production state-machine bugs (deploy pipeline stuck between states, rollout half-applied). Snapshot-then-apply (compute all changes from a consistent read, then write) is the same principle as atomic config rollout vs. read-modify-write races.

---

### Day 8 — Mon 2026-08-22: Weak-Area Drills + Full Mock GCA #2
**Concepts:** Whatever your Day 7 mock exposed as weakest — spend the first 90 minutes drilling *only* that category (re-read the relevant section above, do 2–3 fresh problems in it). Do not review everything evenly; concentrate force where the mock showed the gap.

**Practice 1 — Timed re-attempt of your Day-7 slowest problem**, cold, no notes, to confirm the pattern is now automatic.

**Practice 2 — One fresh problem in your weakest category** (pull from CodeSignal's practice arena, filtered to that topic).

**Full Mock GCA #2 (today):** Same protocol as Day 7 — fresh 4 problems, real 70-minute timer. Compare your score/timing against Mock #1. You should be faster on Q1/Q2 and have a submitted (even if partial) Q4 this time.

**Time management:** By now the standing protocol (read-all-first, time-box per question, submit-early-then-optimize) should need zero conscious thought. If you're still deciding order or checking the clock every 2 minutes, that itself is the thing to fix today.

**DevOps-flavored hygiene:** Before each mock, write one clean line of input-parsing boilerplate you can reuse (`nums = list(map(int, line.split()))` etc.) so you're not reinventing I/O under time pressure — the same "keep a snippets file" discipline as a runbook of common one-liners.

---

### Day 9 — Tue 2026-08-23: Taper — Pattern Recall + Logistics
**Concepts:** No new material. Today is spaced-repetition recall, not learning. Re-read your `progress-log.md` from Days 7–8, skim (don't re-solve) the code snippets in this file for every pattern, and verbally talk through each one's logic in under 60 seconds.

**Practice 1 — Speed-drill:** Re-solve one Q1-tier problem (array/string) and one Q2-tier problem (hashmap) from scratch, both under a combined 15-minute cap, purely to confirm reflexes are sharp — not to learn anything new.

**Practice 2 — Pattern flashcards:** For each of the 6 patterns covered this week (prefix sum, sliding window, hashmap-complement, hashmap-running-state, matrix traversal, BFS/DFS grid), write the one-sentence trigger ("seen X in the problem → reach for Y") from memory without looking.

**Time management:** Do a final dry run of the *environment*, not the algorithms: confirm browser/OS CodeSignal supports, close all other tabs/apps, silence notifications, test your webcam/mic if proctoring requires it, and confirm you know the exact start time and time zone.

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

## Repo Contents

- `README.md` — this file, the day-by-day plan
- `RESEARCH.md` — sources, format research, Capital-One-specific findings, video/course links

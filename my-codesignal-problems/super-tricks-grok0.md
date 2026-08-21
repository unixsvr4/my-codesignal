**Here’s the high-signal set of Python 3 “super tricks” specifically for CodeSignal’s General Coding Assessment (4 questions, 70 minutes).**

### 1. Time Management (Most Important Trick)
- All 4 questions are visible immediately. You can switch freely.
- **Recommended order** (community consensus from high scorers): **Q1 → Q2 → Q4 → Q3**  
  Q3 is often the most implementation-heavy / time-sucking. Doing Q4 before it frequently yields better total score.
- Rough time boxes:
  - Q1: 6–10 min (must be near-perfect and fast)
  - Q2: 10–15 min
  - Q4: 20–25 min
  - Q3: remaining time
- Get a working (even brute-force) solution submitted early for partial credit. CodeSignal keeps your **highest-scoring** submission per question.
- Never leave a question with 0 points if you can write something that passes a few cases.

### 2. Python Power Tools You Must Have Instant Recall For
```python
from collections import Counter, defaultdict, deque
from heapq import heappush, heappop, heapify, nlargest, nsmallest
from bisect import bisect_left, bisect_right, insort
from functools import cache, lru_cache   # Python 3.9+
from itertools import accumulate, groupby, combinations, permutations, product, chain
```

**Highest ROI ones:**
- `Counter(s)` → frequency map in one line. Supports `+`, `-`, `&`, `|`, `.most_common(k)`.
- `defaultdict(list)` / `defaultdict(int)` / `defaultdict(set)` → kills almost all “if key not in d” boilerplate. Perfect for graphs and grouping.
- `deque` → **never** use `list.pop(0)`. Always `deque` for BFS or sliding windows.
- `heapq` → min-heap by default. For max-heap push `-x`. Use tuples `(priority, counter, item)` when items are not comparable.
- `bisect` → binary search / insertion point in sorted lists without writing the loop.
- `@cache` (or `@lru_cache(None)`) → instant memoization for recursive solutions (great when DP appears).

### 3. Syntax & Idioms That Save Minutes + Reduce Bugs
```python
# Swap / multiple assignment
a, b = b, a
x, y, z = 1, 2, 3

# Infinity
INF = float('inf')

# Reverse / slice magic
s[::-1]
arr[i:j:k]

# Enumerate + zip
for i, x in enumerate(arr):
for a, b in zip(list1, list2):
for a, b in zip_longest(list1, list2, fillvalue=0):  # from itertools

# Matrix transpose one-liner
list(zip(*matrix))

# Flatten
[x for row in matrix for x in row]

# Sorted with custom key (very common)
sorted(items, key=lambda x: (-x[1], x[0]))   # descending primary, ascending secondary

# Any / all (short-circuit)
if any(cond for x in arr):
if all(...):

# String building (never += in a loop)
''.join(list_of_chars)

# Dict get with default
d.get(key, 0)
```

### 4. Pattern-Specific Super Tricks
| Pattern              | Python Trick                                      | Why it wins time |
|----------------------|---------------------------------------------------|------------------|
| Frequency / Anagram  | `Counter`                                         | 1–2 lines        |
| Graph / Adjacency    | `defaultdict(list)`                               | No init checks   |
| BFS                  | `deque` + level-size loop                         | Clean & fast     |
| Sliding Window       | `deque` or two pointers + Counter                 | O(n) clean       |
| Top-K                | `heapq.nlargest(k, ...)` or size-k heap           | Built-in         |
| Binary Search on Ans | `bisect` or classic low/high                      | Less off-by-one  |
| Prefix sums          | `list(accumulate(arr))`                           | Instant          |
| Group consecutive    | `itertools.groupby`                               | After sorting    |
| Bit tricks           | `n & (n-1)`, `n.bit_count()`, `1 << k`            | Fast power-of-2  |

### 5. CodeSignal-Specific Execution Tricks
- Write the function signature exactly as given (`def solution(...)`).
- Submit early and often — the platform keeps the best score.
- Use the built-in test cases aggressively. After you pass the visible ones, invent 2–3 edge cases (empty, single element, all same, max constraints).
- Prefer readable code that is correct over clever golf. CodeSignal grades on correctness + implementation quality, not code length.
- If you hit TLE, the most common wins are: switch to `deque`, replace nested loops with a hash map, or add early exits.
- Python integers never overflow — use freely.

### 6. Mental Model for Speed
1. Read all 4 questions in the first 2–3 minutes and decide order.
2. For each question:  
   - Restate the problem + constraints in your head.  
   - Mentally run the example.  
   - Choose the data structure **first** (usually `Counter` / `defaultdict` / `deque` / heap).  
   - Write a correct solution as fast as possible → submit → improve only if needed.
3. Leave comments if you partially solve something (helps partial credit and your own thinking).

### Quick Practice Checklist (do these until automatic)
- Frequency problems with `Counter`
- Graph BFS/DFS with `defaultdict` + `deque`
- Sliding window with two pointers or `deque`
- Custom sorting with tuple keys
- Binary search / `bisect`
- Heap top-k
- Prefix sums + accumulate

Master the above and you will consistently clear the first two questions in under 20–22 minutes total, giving yourself a real shot at Q3 and Q4. That’s the real “super trick” for 70 minutes.

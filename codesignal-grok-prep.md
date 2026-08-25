# Capital One CodeSignal 70-Minute Assessment Prep Guide
## Lead Software Engineer, DevOps | Python 3 | Failsafe 8-Hour Plan

**Deadline reminder:** Complete before August 24, 2026.  
**Goal:** Maximize score on the 4-question General Coding Assessment (GCA) in 70 minutes. Aim for strong completion of Q1–Q3 + partial/full Q4 (target ~500–600 / 600 scale). Passing thresholds reported historically around 300–400+ for advancing (varies; higher is safer for Lead roles).

**Important rules from Capital One / CodeSignal:**
- Digitally proctored: webcam + mic + full screen share + government photo ID verification.
- One sitting, no pause. Timer starts when you begin.
- No unauthorized resources (no AI, no external help, no switching tabs/apps beyond the IDE).
- Use the **same email** as your Capital One application.
- Language: Python 3 (supported; stick to it).
- All 4 questions visible from the start; solve in any order.
- Submit via the green button. Last submitted solution is graded if time runs out.
- Score: 200–600 scale (higher = more questions fully solved + quality). Modules roughly map to Basic Coding / Data Manipulation / Implementation / Problem-Solving.

**What the 4 questions typically look like (from candidate reports 2023–2026 for Capital One / GCA):**
- **Q1 (Easy, ~8–12 min):** Basic array/string manipulation, simple loops, neighbor sums, counting, or straightforward transformations. 5–15 lines of clean code.
- **Q2 (Easy–Medium, ~12–18 min):** Data extraction/parsing, sliding window, hash maps, string pattern matching, or reading-heavy conversion rules. Often finance-flavored (transactions, logs).
- **Q3 (Medium, ~20–25 min):** 2D matrix/grid operations, traversal (BFS/DFS light), simulation, or implementation-heavy logic. Can feel longer.
- **Q4 (Medium–Hard, ~20–30 min):** Optimization with hash maps, stacks/queues, monotonic structures, or more complex data structures. Partial credit helps.

**Common patterns (practice these hard):**
- Arrays & strings (prefix sums, two pointers, sliding window)
- Hash maps / counters / sets
- Matrix / grid simulation or simple traversal
- Parsing / transformation of structured data (lists of transactions, logs)
- Edge cases: empty inputs, single elements, boundaries, zeros/negatives
- Clean, readable Python (no clever one-liners that hide bugs)

**No pure DP or heavy graphs reported as dominant in recent GCA for these roles.** Focus on implementation speed + correctness.

**Recommended solving order (critical for score):**  
**Q1 → Q2 → Q4 → Q3** (or Q1 → Q2 → Q3 if Q4 looks brutal).  
Do **not** get stuck on the hardest one early. Secure easy points first.

**Time budget suggestion:**
- 0–2 min: Scan all 4 questions, pick order.
- Q1: ≤10 min
- Q2: ≤15–18 min
- Q4: ≤25 min (or switch to Q3)
- Q3: remaining time
- Always leave 2–3 min buffer for final submits + edge-case checks.

**Python 3 tips for the IDE:**
- Use `collections.Counter`, `defaultdict`, `deque`
- List comprehensions, `enumerate`, slicing
- Built-ins: `sorted`, `min/max` with key, `zip`
- Type hints optional but clarity helps you
- Write helper functions for readability
- Test with the provided examples + invent 2–3 edge cases yourself
- Avoid recursion depth issues; prefer iterative when possible

---

## 8-Hour Failsafe Preparation Plan

Do this in focused blocks. Total ~8 hours. Prioritize practice under timed conditions. Practice on CodeSignal’s own practice area (app.codesignal.com → Assessments → Practice) + LeetCode Easy/Medium.

### Hour 1: Platform & Mindset Setup (Do first)
1. Create/login to CodeSignal with the **exact same email** as Capital One app.
2. Complete the practice question(s) on CodeSignal to learn the IDE (submit button, test cases, history, language switch).
3. Read official CodeSignal GCA structure & proctoring rules (camera on, quiet room, no interruptions, ID ready).
4. Set up your physical environment now: quiet room, good lighting, strong Wi-Fi (≥500 kb/s), Chrome/Firefox updated, webcam + mic tested, government ID ready, no one entering frame.
5. Decide: Python 3 only. Practice writing code without autocomplete if possible.
6. Mental rule: “Correct > Optimal. Readable > Clever. Submit early and often.”

### Hour 2–3: Core Patterns Drill (Python 3)
Practice these patterns until solutions are automatic (15–25 min each, then review):

**Must-master:**
1. **Array neighbor / prefix transform**  
   Example: Given `a`, return `b` where `b[i] = a[i-1] + a[i] + a[i+1]` (0 for missing).  
   → Simple loop with bounds checks.
2. **Hash map frequency / first duplicate / two-sum variants**  
   Use `Counter` or set.
3. **Sliding window / longest substring with constraints**  
   Two pointers + dict.
4. **String parsing / pattern count**  
   Nested loops or efficient matching.
5. **Matrix / 2D grid simulation or simple flood**  
   Nested loops + visited set if needed.
6. **Log / transaction processing style**  
   Parse list of strings or dicts, filter by month/error, aggregate counts/sums.

**Resources (free):**
- LeetCode: Easy “Two Sum”, “Valid Anagram”, “Best Time to Buy/Sell Stock”, “Move Zeroes”, “Matrix Diagonal Sum”, “Flood Fill”, “Number of Islands” (light), “Longest Substring Without Repeating Characters”.
- CodeSignal practice questions (do at least 4–6).
- Write solutions from scratch in a plain editor first, then paste into CodeSignal IDE.

**Drill method:**  
Solve → time yourself → check edge cases (empty, single, all same, negatives) → rewrite cleaner if needed.

### Hour 4: Full Timed Mock #1 (70 minutes)
1. Go to CodeSignal practice or create a personal 4-problem set of Easy → Medium difficulty (array/string/hash/matrix).
2. Strict 70-min timer. Webcam on (simulate proctoring). No external tabs/AI/phone.
3. Follow the order: Q1 → Q2 → Q4-style → Q3-style.
4. After: Score yourself honestly. Note time spent per question and bugs you hit.
5. Review every mistake. Rewrite the ones you got wrong or partially solved.

**Target for mock:** Fully pass 3 questions + partial on 4th.

### Hour 5: Weak Areas + Finance-Flavored Practice
- Re-drill whatever took longest or broke in the mock (usually matrix or optimization).
- Practice “transaction / log” style problems:
  - Count errors, extract monthly totals, reverse transactions, reconcile ledgers with hash maps.
  - Example mental prompt: Given list of log lines or transaction dicts, return count of errors, list of prices for a month, etc.
- Review Python collections & edge-case checklist:
  - Empty list/string
  - Single element
  - All zeros / negatives
  - Max constraints (think O(n) or O(n log n) max)
  - Off-by-one in loops/indices

### Hour 6: Full Timed Mock #2 (70 minutes) + Speed Polish
- Another strict 70-min mock (different problems, same difficulty ramp).
- Focus on faster scanning of problem statements and writing clean first-draft code.
- After: Compare to Mock #1. Aim for cleaner code and better time allocation.
- Practice submitting early (even if incomplete) so you never lose work.

### Hour 7: Targeted Review + Cheat-Sheet Creation
Create your personal 1-page mental cheat sheet (do **not** bring notes into the real test):
- Solving order reminder
- Time budget
- Python snippets:
  ```python
  from collections import Counter, defaultdict, deque
  # Counter example
  cnt = Counter(arr)
  # Sliding window skeleton
  left = 0
  for right in range(len(s)):
      # update window
      while condition:
          # shrink
          left += 1
  # Matrix iteration
  for i in range(rows):
      for j in range(cols):
          ...
  ```
- Edge-case checklist
- “If stuck > 8 min on a question → move on / partial submit”
- Proctoring checklist (ID, lighting, quiet, close other apps)

Re-solve 3–4 problems you previously missed under 15-min pressure.

### Hour 8: Final Polish + Rest / Logistics
1. One more light 30–40 min practice session (2–3 problems) focusing on speed and readability.
2. Rehearse the first 5 minutes of the real assessment:
   - Accept rules
   - Choose Python 3
   - Scan all 4 questions
   - Start Q1
3. Logistics final check:
   - Strong internet, charged laptop, quiet room reserved
   - Government ID ready
   - Browser updated, camera/mic tested
   - No food/drink that requires leaving seat (or plan carefully)
   - Phone on Do Not Disturb / in another room
4. Sleep well. Light review of cheat sheet only. No heavy coding the night before if possible.
5. Day-of: Arrive early to the “room”, test everything 15 min before starting the link.

---

## Test-Day Execution Checklist

**Before clicking “Start”:**
- [ ] Quiet room, door closed, no interruptions possible
- [ ] Webcam + mic + screen share working
- [ ] Government photo ID ready for verification
- [ ] Python 3 selected
- [ ] Water nearby, comfortable seating
- [ ] Mental commitment: “I will secure Q1 & Q2 fully, then attack Q4 or Q3”

**During:**
1. 0–2 min: Read all 4 titles + examples. Decide order (default Q1→Q2→Q4→Q3).
2. Attack Q1 hard and fast. Write clean code. Test examples + 1–2 edges. Submit.
3. Same for Q2.
4. For harder ones: Write a correct (even if slower) solution first. Optimize only if time left.
5. If stuck 8+ min: Leave a partial solution that passes some tests, move on, return later.
6. Use the IDE’s test runner frequently.
7. Keep variable names readable (`transaction_id`, `error_count` not `x`, `y`).
8. Final 3 min: Ensure all attempted questions have a submitted version.

**Scoring mindset:** Full solutions on easier questions + partial on hard ones beats incomplete hard questions. Code quality and edge handling matter.

---

## Sample Problem Skeletons (Python 3) – Practice These Patterns

### 1. Neighbor Sum (classic Q1 style)
```python
def solution(a):
    n = len(a)
    b = [0] * n
    for i in range(n):
        left = a[i-1] if i > 0 else 0
        right = a[i+1] if i < n-1 else 0
        b[i] = left + a[i] + right
    return b
```

### 2. Frequency / First Duplicate
```python
from collections import Counter
def solution(a):
    seen = set()
    for x in a:
        if x in seen:
            return x
        seen.add(x)
    return -1
```

### 3. Sliding Window Skeleton
```python
def solution(s, k):
    from collections import defaultdict
    count = defaultdict(int)
    left = 0
    max_len = 0
    for right in range(len(s)):
        count[s[right]] += 1
        while len(count) > k:  # or other condition
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len
```

### 4. Simple Matrix / Grid Count
```python
def solution(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    count = 0
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == 1:  # or condition
                count += 1
                # optional: mark visited or flood
    return count
```

### 5. Transaction / Log Aggregation Style
```python
from collections import defaultdict
def solution(transactions, target_month):
    # transactions = list of dicts or tuples (id, amount, month, type, ...)
    monthly = defaultdict(float)
    errors = []
    for t in transactions:
        if t["type"] == "error":
            errors.append(t)
        monthly[t["month"]] += t["amount"]
    return {
        "error_count": len(errors),
        "month_total": monthly[target_month],
        # etc.
    }
```

---

## Final Notes for Lead DevOps Role
The CodeSignal is a general coding filter (not DevOps-specific). Later Power Day will cover Docker, pipelines, Git, logs, CI/CD, etc. For this OA, pure coding speed + correctness in Python is the only gate.

**Do not** use generative AI or any external help during the real assessment — Capital One explicitly prohibits it and consequences are severe.

You have everything needed. Follow the 8-hour plan, simulate proctoring, master the order and patterns, and you will maximize your chance of advancing.

Good luck — go get that Power Day invite.

---
*Prepared from public candidate reports, CodeSignal official docs, and Capital One process descriptions (2023–2026). Patterns are representative; exact questions vary.*

**Master Python Standard Library Modules (Interview / CodeSignal Edition)**

Focus only on the modules that give the biggest speed and correctness advantages under time pressure. Master these and you will write cleaner, faster, less buggy code than 90% of candidates.

### Priority Ranking (Learn in This Order)

| Priority | Module          | Why It Matters                          | Mastery Time |
|----------|-----------------|-----------------------------------------|--------------|
| 1        | `collections`   | Counter, defaultdict, deque             | Highest ROI  |
| 2        | `heapq`         | Priority queues, top-K, Dijkstra        | Critical     |
| 3        | `bisect`        | Binary search on sorted arrays          | High         |
| 4        | `itertools`     | Combinatorics, grouping, accumulation   | High         |
| 5        | `functools`     | Memoization, reduce, partial            | Medium-High  |
| 6        | `math` + builtins | Math helpers, infinity, etc.          | Medium       |

---

### 1. `collections` — The King

```python
from collections import Counter, defaultdict, deque, namedtuple
```

#### Counter (Frequency King)
```python
c = Counter("abracadabra")          # Counter({'a': 5, 'b': 2, 'r': 2, ...})
c.most_common(2)                    # [('a', 5), ('b', 2)]
c['z']                              # 0 (never KeyError)
c1 + c2, c1 - c2, c1 & c2, c1 | c2  # multiset arithmetic
list(c.elements())                  # expand back to items
```

**Use when**: anagrams, frequency maps, top-K frequent, character counts, majority element.

#### defaultdict
```python
graph = defaultdict(list)
graph[u].append(v)                  # no "if u not in graph"

counts = defaultdict(int)
counts[x] += 1

nested = defaultdict(lambda: defaultdict(int))
```

**Use when**: building graphs, grouping items, accumulating values. Eliminates almost all `if key not in d` boilerplate.

#### deque (Never use list as queue)
```python
q = deque()
q.append(x)         # right
q.appendleft(x)     # left
q.pop()             # right
q.popleft()         # left  ← O(1)
q.rotate(1)
dq = deque(maxlen=k)  # automatic sliding window
```

**Use when**: BFS, sliding window maximum/minimum, any queue/stack that needs both ends.

#### namedtuple (Readable immutable records)
```python
Point = namedtuple('Point', ['x', 'y'])
p = Point(3, 4)
p.x, p.y
```

---

### 2. `heapq` — Priority Queues

```python
import heapq

heap = [3, 1, 4]
heapq.heapify(heap)                 # O(n) in-place → min-heap
heapq.heappush(heap, 2)
smallest = heapq.heappop(heap)

# Max-heap trick
heapq.heappush(heap, -x)
largest = -heapq.heappop(heap)

# Top-K
heapq.nlargest(k, iterable, key=...)
heapq.nsmallest(k, iterable, key=...)

# Safe push of non-comparable items
from itertools import count
counter = count()
heappush(heap, (priority, next(counter), item))
```

**Pro tips**:
- Prefer `heappushpop` / `heapreplace` over separate push + pop.
- Always use a tie-breaker (counter) when items can be equal or unorderable.

---

### 3. `bisect` — Binary Search Without Writing the Loop

```python
from bisect import bisect_left, bisect_right, insort_left, insort_right

arr = [1, 3, 3, 5, 7]
bisect_left(arr, 3)     # 1 (leftmost insertion point / first ≥)
bisect_right(arr, 3)    # 3 (rightmost insertion point / first >)
# Count occurrences of x
bisect_right(arr, x) - bisect_left(arr, x)

insort_left(arr, 4)     # keep sorted while inserting
```

**Classic patterns**:
- Binary search on answer
- Finding insertion point
- Counting range in sorted array
- Maintaining a sorted list of active intervals / windows

---

### 4. `itertools` — Combinatorics & Iteration Power

```python
from itertools import (
    combinations, permutations, product,
    accumulate, groupby, chain, islice,
    zip_longest, pairwise   # 3.10+
)

list(combinations([1,2,3], 2))          # [(1,2), (1,3), (2,3)]
list(permutations('ab', 2))
list(product([0,1], repeat=3))          # all binary strings of length 3

list(accumulate([1,2,3,4]))             # prefix sums: [1,3,6,10]
list(accumulate(arr, max))              # running maximum

# Group consecutive identical items (must be sorted first)
for key, group in groupby(sorted(arr)):
    ...

list(chain.from_iterable(matrix))       # flatten
list(zip_longest(a, b, fillvalue=0))
```

---

### 5. `functools` — Memoization & Functional Tools

```python
from functools import cache, lru_cache, reduce, partial, cmp_to_key

@cache                          # Python 3.9+ (unlimited)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)

@lru_cache(maxsize=None)        # older Python
def dp(...): ...

reduce(lambda a, b: a ^ b, nums)   # XOR of all elements
```

**Use `@cache` aggressively** on pure recursive functions (tree DP, combinatorial recursion, etc.).

---

### 6. Essential Built-ins + `math`

```python
import math

float('inf'), float('-inf')
math.inf, math.isinf(x)
math.ceil, math.floor, math.sqrt, math.gcd, math.lcm (3.9+)
math.comb(n, k), math.perm(n, k)   # 3.8+

# Extremely useful builtins
any(...), all(...)
max(arr, key=...), min(arr, key=...)
sorted(arr, key=lambda x: (-x[1], x[0]))   # multi-key sort
```

---

### Quick Mastery Checklist

**You truly master a module when you can**:
1. Import it and use the main classes/functions from memory.
2. Know the time complexity of the key operations.
3. Instantly recognize the pattern that should use it.
4. Write the clean version instead of the verbose version under pressure.

**Daily drills** (10–15 min):
- Rewrite 3 LeetCode solutions using only these modules.
- Force yourself to use `Counter` / `defaultdict` / `deque` / `heapq` / `bisect` even when a longer solution works.
- Practice the max-heap and multi-key sort patterns until automatic.

### One-Page Import Template (Copy-Paste Ready)

```python
from collections import Counter, defaultdict, deque
from heapq import heappush, heappop, heapify, nlargest, nsmallest
from bisect import bisect_left, bisect_right, insort
from itertools import accumulate, combinations, permutations, product, groupby, chain
from functools import cache, lru_cache, reduce
import math
```

Master these and your CodeSignal / interview code will be dramatically shorter, clearer, and more reliable.

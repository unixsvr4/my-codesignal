"""
Solution for: parallel_courses_ii
"""

Here is the audited, optimized, and clean Python 3 solution for **Parallel Courses II**.

### Optimized Implementation

```python
from itertools import combinations


def solution(n: int, relations: list[list[int]], k: int) -> int:
    """Calculates the minimum number of semesters needed to take all n courses.

    Uses bitmask Dynamic Programming. State transitions process reachable course
    subsets in topological bitmask order.

    Time Complexity:
        O(2^n * binom(n, k)) in the worst case, as there are 2^n mask states
        and at most binom(n, k) combinations evaluated per state.

    Space Complexity:
        O(2^n) to maintain the DP array storing the minimum semesters for each state.
    """
    prereq = [0] * n
    for u, v in relations:
        prereq[v - 1] |= 1 << (u - 1)

    dp = [float("inf")] * (1 << n)
    dp[0] = 0
    full_mask = (1 << n) - 1

    for mask in range(1 << n):
        if dp[mask] == float("inf"):
            continue
        if mask == full_mask:
            return dp[mask]

        # Identify all courses available to take in the current semester
        available = [
            i
            for i in range(n)
            if not (mask & (1 << i)) and (mask & prereq[i]) == prereq[i]
        ]

        # If available courses <= k, taking all available courses is always optimal
        if len(available) <= k:
            nxt_mask = mask
            for c in available:
                nxt_mask |= 1 << c
            if dp[nxt_mask] > dp[mask] + 1:
                dp[nxt_mask] = dp[mask] + 1
        else:
            # Try all subsets of available courses of size k
            for comb in combinations(available, k):
                nxt_mask = mask
                for c in comb:
                    nxt_mask |= 1 << c
                if dp[nxt_mask] > dp[mask] + 1:
                    dp[nxt_mask] = dp[mask] + 1

    return dp[full_mask]
```

---

### Key Improvements & Optimizations

1. **Greedy Subset Pruning (`len(available) <= k`)**:
   - When the count of available courses is less than or equal to $k$, taking all available courses in the current semester is strictly optimal (taking fewer courses can never unlock prerequisites faster). This avoids unnecessary subset generation.

2. **C-Accelerated Subset Generation (`itertools.combinations`)**:
   - When `len(available) > k`, we only generate combinations of size **exactly** $k$. Using standard library `combinations` is significantly faster than standard recursive backtracking or full submask iteration ($O(2^M)$).

3. **Topological Mask Iteration**:
   - Because adding courses strictly increases the bitmask value (`nxt_mask > mask`), processing masks in natural integer order (`0` to `2^n - 1`) guarantees that `dp[mask]` is finalized upon arrival. This enables early exit as soon as `mask == full_mask`.
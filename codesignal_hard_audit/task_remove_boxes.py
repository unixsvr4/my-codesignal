"""
Solution for: remove_boxes
"""

Here is the audit and optimized Python 3 solution for the **Remove Boxes** task.

### Code Audit & Optimizations Made
1. **Run-Length Encoding (RLE) Preprocessing**: Consecutive boxes of the same color are compressed into `(color, count)` pairs before running DP. This significantly shrinks the state space ($M \le N$) and avoids repetitive in-recursion scanning loops.
2. **Idiomatic Top-Down Memoization**: Replaced manual 3D matrix initialization with Python’s built-in `@lru_cache(maxsize=None)` decorator for cleaner, standard Python 3 code.
3. **Type Annotations & Clean Structure**: Included explicit type hinting and handled potential edge cases (e.g., empty input list).

---

### Python 3 Solution

```python
from functools import lru_cache


def solution(boxes: list[int]) -> int:
    """Calculates the maximum points earned by removing contiguous boxes of the same color.

    Time Complexity: O(N^4) upper bound, practically O(N^3) due to memoized state transitions.
    Space Complexity: O(N^3) auxiliary space for recursion stack and memoization cache.
    """
    if not boxes:
        return 0

    # Preprocess and compress adjacent identical boxes into (color, count) tuples
    colors: list[int] = []
    counts: list[int] = []
    for box in boxes:
        if colors and colors[-1] == box:
            counts[-1] += 1
        else:
            colors.append(box)
            counts.append(1)

    @lru_cache(maxsize=None)
    def dfs(l: int, r: int, k: int) -> int:
        if l > r:
            return 0

        # Case 1: Remove colors[r] along with the k extra boxes of the same color attached after it
        max_points = dfs(l, r - 1, 0) + (counts[r] + k) ** 2

        # Case 2: Keep colors[r] and merge it with a matching earlier block colors[i]
        for i in range(l, r):
            if colors[i] == colors[r]:
                points = dfs(l, i, counts[r] + k) + dfs(i + 1, r - 1, 0)
                if points > max_points:
                    max_points = points

        return max_points

    return dfs(0, len(colors) - 1, 0)
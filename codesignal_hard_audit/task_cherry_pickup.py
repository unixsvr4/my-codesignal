"""
Solution for: cherry_pickup
"""

Here is an optimized, clean, and production-ready Python 3 implementation using bottom-up dynamic programming with a rolling 2D state space.

### Optimized Implementation

```python
def solution(grid: list[list[int]]) -> int:
    """
    Calculates the maximum cherries collected in a round-trip traversal (0,0) -> (n-1,n-1) -> (0,0).
    Uses a 2-pointer DP approach moving both paths simultaneously from start to end.

    Time Complexity: O(N^3) - Iterates over 2N steps, with O(N^2) state comparisons per step.
    Space Complexity: O(N^2) - Maintained using two 2D matrix buffers for space optimization.
    """
    n = len(grid)
    if grid[0][0] == -1 or grid[n - 1][n - 1] == -1:
        return 0

    # dp[r1][r2] stores the max cherries collected when 
    # Person 1 is at (r1, k - r1) and Person 2 is at (r2, k - r2) at step k.
    dp = [[-1] * n for _ in range(n)]
    dp[0][0] = grid[0][0]

    # Total steps k = r + c ranges from 1 to 2*n - 2
    for k in range(1, 2 * n - 1):
        next_dp = [[-1] * n for _ in range(n)]
        min_r = max(0, k - (n - 1))
        max_r = min(n - 1, k)

        for r1 in range(min_r, max_r + 1):
            c1 = k - r1
            if grid[r1][c1] == -1:
                continue

            for r2 in range(min_r, max_r + 1):
                c2 = k - r2
                if grid[r2][c2] == -1:
                    continue

                # Transition from step k - 1
                prev_max = -1
                for pr1 in (r1, r1 - 1):
                    for pr2 in (r2, r2 - 1):
                        if 0 <= pr1 < n and 0 <= pr2 < n and dp[pr1][pr2] != -1:
                            if dp[pr1][pr2] > prev_max:
                                prev_max = dp[pr1][pr2]

                if prev_max != -1:
                    cherries = grid[r1][c1] if r1 == r2 else grid[r1][c1] + grid[r2][c2]
                    next_dp[r1][r2] = prev_max + cherries

        dp = next_dp

    return max(0, dp[n - 1][n - 1])
```

### Audit Key Improvements
1. **Iterative Dynamic Programming (Bottom-Up)**: Replaced recursive DP and memoization dictionary with an iterative DP array. This eliminates recursion depth limits, stack frames overhead, and tuple hashing costs.
2. **Space Optimization**: Reduced state tracking from 3D/4D matrix down to rolling 2D arrays (`dp` and `next_dp`) since step $k = r + c$ uniquely defines column indices ($c1 = k - r1$ and $c2 = k - r2$).
3. **Boundary Optimization**: Constrained $r1$ and $r2$ loop bounds dynamically (`min_r` to `max_r`) for step $k$, avoiding unnecessary cell iterations outside grid boundaries.
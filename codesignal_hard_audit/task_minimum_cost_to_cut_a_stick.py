"""
Solution for: minimum_cost_to_cut_a_stick
"""

Here is the optimized Python 3 solution for the **Minimum Cost to Cut a Stick** task, using **Knuth's Optimization** to improve the time complexity from $O(M^3)$ to $O(M^2)$, where $M$ is the number of cuts plus the stick endpoints.

### Optimized Solution

```python
def solution(n: int, cuts: list[int]) -> int:
    """Calculates the minimum cost to cut a wooden stick of length `n` at specified positions.

    Uses Dynamic Programming with Knuth's Optimization (quadrangle inequality property).

    Time Complexity:
        O(M^2), where M = len(cuts) + 2. Knuth's optimization bounds the inner search
        range for the optimal cut point 'k' such that total iterations over all states sum to O(M^2).

    Space Complexity:
        O(M^2) to maintain the DP table and the optimal cut position lookup table.
    """
    # Include boundaries 0 and n, and sort cut positions
    cuts = [0] + sorted(cuts) + [n]
    m = len(cuts)

    if m <= 2:
        return 0

    dp = [[0] * m for _ in range(m)]
    opt = [[0] * m for _ in range(m)]

    # Base cases for subproblems of length 2 (1 cut between boundaries)
    for i in range(m - 2):
        dp[i][i + 2] = cuts[i + 2] - cuts[i]
        opt[i][i + 2] = i + 1

    # Fill DP table for interval lengths from 3 to m-1
    for length in range(3, m):
        for i in range(m - length):
            j = i + length
            cost = cuts[j] - cuts[i]
            min_dp = float("inf")
            best_k = opt[i][j - 1]

            # Knuth's Optimization: opt[i][j-1] <= opt[i][j] <= opt[i+1][j]
            for k in range(opt[i][j - 1], opt[i + 1][j] + 1):
                current_cost = dp[i][k] + dp[k][j]
                if current_cost < min_dp:
                    min_dp = current_cost
                    best_k = k

            dp[i][j] = min_dp + cost
            opt[i][j] = best_k

    return dp[0][m - 1]
```

### Key Improvements & Quality Audit:
1. **Knuth's Optimization ($O(M^2)$ vs $O(M^3)$)**: 
   Since the cost function $w(i, j) = \text{cuts}[j] - \text{cuts}[i]$ satisfies the Quadrangle Inequality ($w(a, c) + w(b, d) \le w(a, d) + w(b, c)$), the optimal split point $opt[i][j]$ satisfies $opt[i][j-1] \le opt[i][j] \le opt[i+1][j]$. This eliminates unnecessary inner loop iterations.
2. **Cleanliness & Type Annotations**: Uses standard Python typing and standard library functions without external dependencies.
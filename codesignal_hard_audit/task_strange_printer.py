"""
Solution for: strange_printer
"""

### Code Review & Audit

The original solution implements dynamic programming correctly in principle, but has a few performance and edge-case drawbacks:
1. **Redundant Characters**: Input strings often contain consecutive duplicate characters (e.g., `"aaabbb"`). The printer can handle contiguous duplicates in a single turn. Preprocessing the string to remove adjacent duplicates significantly reduces $N$ and optimizes execution time.
2. **Suboptimal Transition**: When `s[i] == s[j]`, the state `dp[i][j]` simplifies directly to `dp[i][j - 1]` (or `dp[i + 1][j]`), avoiding an $O(N)$ inner loop search.
3. **Edge Cases**: Empty input string `s = ""` will cause indexing errors or invalid bounds.

---

### Optimized Python 3 Solution

```python
def solution(s: str) -> int:
    """
    Calculates the minimum number of turns needed to print a target string `s`.

    Time Complexity: O(N^3), where N is the length of `s` after removing consecutive 
                     duplicate characters (N <= len(s)).
    Space Complexity: O(N^2) for the 2D DP array.
    """
    if not s:
        return 0

    # Collapse contiguous duplicate characters to reduce problem size N
    filtered = []
    for char in s:
        if not filtered or filtered[-1] != char:
            filtered.append(char)

    n = len(filtered)
    dp = [[0] * n for _ in range(n)]

    # Fill DP table bottom-up
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            if filtered[i] == filtered[j]:
                # Printing filtered[i] can be extended to filtered[j] in the same stroke
                dp[i][j] = dp[i][j - 1]
            else:
                # Try splitting at all possible middle points k
                dp[i][j] = min(dp[i][k] + dp[k + 1][j] for k in range(i, j))

    return dp[0][n - 1]
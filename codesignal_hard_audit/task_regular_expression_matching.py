"""
Solution for: regular_expression_matching
"""

Here is the optimized Python 3 solution using 1D Dynamic Programming to achieve $O(N)$ auxiliary space complexity.

```python
def solution(s: str, p: str) -> bool:
    """
    Determines if the input string `s` matches the regular expression pattern `p`.

    Supports:
      '.' Matches any single character.
      '*' Matches zero or more of the preceding element.

    Time Complexity: O(M * N) where M = len(s) and N = len(p).
                     Each state in the M x N DP grid is processed once.
    Space Complexity: O(N) auxiliary space, optimized from O(M * N) by storing 
                      only the current and previous DP rows.
    """
    m, n = len(s), len(p)
    
    # dp[j] stores whether s[:i] matches p[:j] for the previous row (i-1)
    dp = [False] * (n + 1)
    dp[0] = True

    # Base case: matching empty string s with patterns containing '*'
    for j in range(2, n + 1):
        if p[j - 1] == '*':
            dp[j] = dp[j - 2]

    for i in range(1, m + 1):
        curr = [False] * (n + 1)
        s_char = s[i - 1]
        for j in range(1, n + 1):
            p_char = p[j - 1]
            
            if p_char == '*':
                prev_p_char = p[j - 2]
                match = (s_char == prev_p_char or prev_p_char == '.')
                # curr[j - 2]: Zero occurrences of pattern's preceding element
                # dp[j] and match: One or more occurrences of pattern's preceding element
                curr[j] = curr[j - 2] or (dp[j] and match)
            else:
                match = (s_char == p_char or p_char == '.')
                curr[j] = dp[j - 1] and match
                
        dp = curr

    return dp[n]
```

### Key Optimizations
1. **Space Optimization**: Reduced space complexity from $O(M \times N)$ to $O(N)$ by keeping track of only two 1D arrays (`dp` for $i - 1$ and `curr` for $i$).
2. **Variable Caching**: Pre-extracted `s[i - 1]` and `p[j - 1]` values into `s_char` and `p_char` to minimize redundant index lookups during loop iterations.
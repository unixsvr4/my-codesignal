"""
Solution for: longest_common_subsequence
"""

Here is the optimized, clean Python 3 solution for the **Longest Common Subsequence** task.

### Optimized Implementation

```python
def solution(text1: str, text2: str) -> int:
    """Calculates the length of the longest common subsequence of two strings.

    Time Complexity: O(m * n)
        Where m and n are the lengths of text1 and text2 respectively. Every cell
        in the virtual m x n matrix is visited once.

    Space Complexity: O(min(m, n))
        Optimized from O(m * n) to O(min(m, n)) by swapping text1 and text2 if needed
        and retaining only a single 1D DP array corresponding to the shorter string.
    """
    # Ensure text2 is always the shorter string to minimize auxiliary space usage
    if len(text1) < len(text2):
        text1, text2 = text2, text1

    n = len(text2)
    dp = [0] * (n + 1)

    for char1 in text1:
        prev_diag = 0  # Stores dp[i-1][j-1]
        for j in range(1, n + 1):
            temp = dp[j]
            if char1 == text2[j - 1]:
                dp[j] = prev_diag + 1
            else:
                dp[j] = max(dp[j], dp[j - 1])
            prev_diag = temp

    return dp[n]
```

### Key Improvements
1. **Space Optimization**: Reduced auxiliary memory usage from $O(m \times n)$ to $O(\min(m, n))$ by keeping a single 1D state array and tracking the top-left diagonal cell (`prev_diag`).
2. **Dynamic Swapping**: Automatically ensures the 1D state array is allocated based on the shorter input string.
3. **Execution Efficiency**: Eliminates redundant nested indexing by directly iterating through `text1` characters.
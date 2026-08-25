"""
Solution for: edit_distance
"""

Here is the optimized Python 3 solution for the **Edit Distance** task.

### Optimized Solution

```python
def solution(word1: str, word2: str) -> int:
    """
    Calculates the minimum number of operations required to convert word1 to word2.

    Time Complexity: O(m * n) - where m and n are the lengths of word1 and word2.
    Space Complexity: O(min(m, n)) - optimized space by using a single 1D DP array.
    """
    # Ensure word2 is the shorter string to minimize space complexity
    if len(word1) < len(word2):
        word1, word2 = word2, word1

    m, n = len(word1), len(word2)
    
    # dp[j] will store the edit distance between word1[:i] and word2[:j]
    dp = list(range(n + 1))

    for i in range(1, m + 1):
        prev = dp[0]  # Equivalent to dp[i-1][0]
        dp[0] = i     # Equivalent to dp[i][0]
        
        for j in range(1, n + 1):
            temp = dp[j]  # Store top cell (dp[i-1][j]) before overwriting
            if word1[i - 1] == word2[j - 1]:
                dp[j] = prev
            else:
                # 1 + min(Delete: dp[j], Insert: dp[j-1], Replace: prev)
                dp[j] = 1 + min(dp[j], dp[j - 1], prev)
            prev = temp

    return dp[n]
```

---

### Audit Summary & Optimizations Made:
1. **Space Complexity Reduction ($O(m \times n) \rightarrow O(\min(m, n))$)**:
   - The initial algorithm maintained a full $(m + 1) \times (n + 1)$ matrix.
   - Since calculating row $i$ only requires values from row $i-1$, we reduced the state memory down to a single 1D array (`dp`) and a single scalar (`prev`) to track top-left diagonal values.
   - Swapping inputs ensures memory usage is bound to the smaller string length: $O(\min(m, n))$.

2. **Time Complexity ($O(m \times n)$)**:
   - Remains optimal as every cell state transition in the string cross-product matrix must be evaluated.
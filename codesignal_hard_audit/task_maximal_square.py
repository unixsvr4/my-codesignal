"""
Solution for: maximal_square
"""

Here is an audit review of Task #62 (**Maximal Square**) along with an optimized Python 3 implementation.

### Task Audit Summary
- **Current Approach**: Dynamic Programming using a 2D matrix (`O(m * n)` time, `O(m * n)` space).
- **Optimization Opportunity**: Space complexity can be improved from `O(m * n)` to `O(n)` by using a 1D DP array along with a single auxiliary variable to track the top-left diagonal cell (`dp[i-1][j-1]`).
- **Type Safety**: Matrix inputs in CodeSignal tasks can sometimes vary between integer `1`/`0` and string `'1'`/`'0'`. The solution handles both gracefully.

---

### Optimized Python 3 Solution

```python
def solution(matrix):
    """
    Finds the area of the largest square containing only 1s in a binary matrix.

    Time Complexity:
        O(m * n): We traverse each cell of the m x n matrix exactly once.

    Space Complexity:
        O(n): We maintain a 1D DP array of size (n + 1) to store row state transitions,
              reducing space from O(m * n) to O(n).
    """
    if not matrix or not matrix[0]:
        return 0

    m, n = len(matrix), len(matrix[0])
    dp = [0] * (n + 1)
    max_side = 0

    for i in range(1, m + 1):
        prev_diagonal = 0  # Holds dp[i-1][j-1] for the current cell
        for j in range(1, n + 1):
            temp = dp[j]  # Store current dp[j] before updating, as it becomes prev_diagonal for (j + 1)
            
            # Check for both character '1' and integer 1
            if str(matrix[i - 1][j - 1]) == '1':
                dp[j] = min(dp[j], dp[j - 1], prev_diagonal) + 1
                if dp[j] > max_side:
                    max_side = dp[j]
            else:
                dp[j] = 0
                
            prev_diagonal = temp

    return max_side * max_side
"""
Solution for: k_inverse_pairs_array
"""

An audited, highly optimized Python 3 solution for the **K Inverse Pairs Array** task.

### Optimized Python 3 Solution

```python
def solution(n: int, k: int) -> int:
    """
    Calculates the number of arrays consisting of numbers from 1 to n 
    that have exactly k inverse pairs.

    Time Complexity:
        O(n * k) - bounded by O(n * min(k, n^2 / 2)) due to strict loop range 
        capping based on maximum theoretical inverse pairs for each prefix length.

    Space Complexity:
        O(k) - dynamically uses two 1D arrays of size k + 1 for rolling DP state updates.
    """
    MOD = 10**9 + 7

    # Base boundary cases
    if k == 0:
        return 1
    if k < 0 or k > n * (n - 1) // 2:
        return 0

    dp = [0] * (k + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        new_dp = [0] * (k + 1)
        prefix = 0
        # The maximum possible inverse pairs with i elements is i * (i - 1) // 2
        max_k = min(k, i * (i - 1) // 2)

        for j in range(max_k + 1):
            prefix = (prefix + dp[j]) % MOD
            if j >= i:
                prefix = (prefix - dp[j - i]) % MOD
            new_dp[j] = prefix

        dp = new_dp

    return dp[k]
```

### Key Optimizations & Audit Notes

1. **Early Termination & Bounds Check**:
   - Arrays of length `n` can have at most $\frac{n(n-1)}{2}$ inverse pairs. If $k$ exceeds this or is negative, the function immediately returns `0`.

2. **Loop Range Pruning (`max_k`)**:
   - At iteration $i$, we cap the inner loop to $\min(k, \frac{i(i-1)}{2})$. This avoids unnecessary dynamic programming calculations for invalid inverse pair counts during intermediate steps.

3. **Prefix Sum Sliding Window**:
   - Computes state transitions in $O(1)$ time per state using a sliding prefix sum (`prefix = prefix + dp[j] - dp[j - i]`), reducing overall time complexity from $O(n \cdot k^2)$ down to $O(n \cdot k)$.

4. **Pythonic Modulo Handling**:
   - Python's `%` operator natively handles negative operands and wraps them cleanly into the range `[0, MOD - 1]`, eliminating redundant `+ MOD` operations.
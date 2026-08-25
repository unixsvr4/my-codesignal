"""
Solution for: burst_balloons
"""

Here is the audited and optimized Python 3 solution for the **Burst Balloons** task.

### Optimized Python 3 Solution

```python
def solution(nums: list[int]) -> int:
    """Calculates the maximum coins obtainable by bursting balloons optimally.

    Time Complexity:
        O(n^3), where n is the number of non-zero elements in `nums`.
        Removing zero balloons significantly reduces runtime in sparse inputs.

    Space Complexity:
        O(n^2), to maintain the 2D DP table.
    """
    # Optimization: Zero balloons yield 0 coins when burst. Bursting them first
    # brings adjacent non-zero balloons together, which is always optimal.
    vals = [x for x in nums if x > 0]
    if not vals:
        return 0

    # Add virtual boundary balloons with value 1
    vals = [1] + vals + [1]
    n = len(vals)
    
    # dp[left][right] stores max coins gained from balloons strictly between `left` and `right`
    dp = [[0] * n for _ in range(n)]

    # Iterate backwards for `left` to ensure dependencies (dp[i][right]) are calculated first
    for left in range(n - 3, -1, -1):
        dp_left = dp[left]
        val_left = vals[left]
        for right in range(left + 2, n):
            val_lr = val_left * vals[right]
            max_coins = 0
            # `i` represents the LAST balloon to burst in interval (left, right)
            for i in range(left + 1, right):
                coins = val_lr * vals[i] + dp_left[i] + dp[i][right]
                if coins > max_coins:
                    max_coins = coins
            dp_left[right] = max_coins

    return dp[0][n - 1]
```

### Key Audit Notes & Optimizations:
1. **Zero Filtering Optimization**: Bursting balloons with a value of `0` yields `0` coins and merges adjacent multipliers. Eliminating zeros upfront avoids redundant dynamic programming subproblems and improves execution speed without affecting correctness.
2. **Loop Inversion for Cache Locality**: Iterating `left` backwards from `n - 3` to `0` simplifies interval calculation, allows caching of `dp[left]` references locally, and avoids unnecessary call-stack overhead from top-down recursion.
3. **Inner Loop Efficiency**: Replaced `max()` generator expressions with an explicit Python loop to eliminate generator instantiation overhead inside the inner $O(n^3)$ iteration.
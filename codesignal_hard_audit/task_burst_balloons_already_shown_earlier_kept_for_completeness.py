"""
Solution for: burst_balloons_already_shown_earlier_kept_for_completeness
"""

Here is the optimized, production-ready Python 3 solution for the **Burst Balloons** task.

### Python 3 Solution

```python
def solution(nums: list[int]) -> int:
    """Calculates the maximum coins that can be collected by bursting balloons optimaly.

    Dynamic Programming Approach:
    Instead of considering which balloon to burst first, we consider which balloon `k`
    is the LAST to be burst in a range (left, right). This decouples the subproblems,
    allowing us to use range-based DP.

    Time Complexity: O(n^3), where n is the number of non-zero balloons.
                     There are O(n^2) states and each state takes O(n) to compute.
    Space Complexity: O(n^2), used for the 2D DP memoization table.

    :param nums: List of integers representing balloon values.
    :return: The maximum number of coins collected.
    """
    # Filtering zeros is an optimization: bursting zero balloons yields 0 coins
    # and removing them early does not decrease the product of non-zero balloons.
    val = [1] + [x for x in nums if x > 0] + [1]
    n = len(val)

    # dp[i][j] stores max coins collected from bursting all balloons strictly between i and j
    dp = [[0] * n for _ in range(n)]

    # Iterate over all possible range lengths of balloons to burst
    for length in range(1, n - 1):
        for left in range(0, n - 1 - length):
            right = left + length + 1
            
            # Find the optimal balloon k to burst last in the range (left, right)
            max_coins = 0
            for k in range(left + 1, right):
                coins = (
                    dp[left][k] 
                    + dp[k][right] 
                    + val[left] * val[k] * val[right]
                )
                if coins > max_coins:
                    max_coins = coins
            
            dp[left][right] = max_coins

    return dp[0][n - 1]


# Optional alias for standard naming convention
burst_balloons = solution
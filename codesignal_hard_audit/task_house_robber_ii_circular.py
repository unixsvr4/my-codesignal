"""
Solution for: house_robber_ii_circular
"""

### Quality Assurance Audit & Code Review

#### Audit Summary
* **Correctness:** The baseline logic correctly reduces the circular constraint problem to two linear subproblems (excluding the first house vs. excluding the last house).
* **Efficiency:** The provided code uses slicing (`nums[:-1]` and `nums[1:]`), which creates copy arrays resulting in $\mathcal{O}(N)$ auxiliary space complexity. 
* **Optimization Goal:** Optimize space complexity from $\mathcal{O}(N)$ to $\mathcal{O}(1)$ by replacing array slicing with explicit index boundaries.

---

### Optimized Python 3 Solution

```python
def solution(nums: list[int]) -> int:
    """Calculates the maximum money that can be robbed from houses in a circle.

    Since houses are circular, robbing the first house precludes robbing the last house.
    Thus, the problem decomposes into the maximum of two linear House Robber subproblems:
    1. Houses from index 0 to N - 2 (excluding the last house)
    2. Houses from index 1 to N - 1 (excluding the first house)

    Time Complexity: O(N) where N is the number of houses. We iterate through the array at most twice.
    Space Complexity: O(1) auxiliary space. Uses pointer tracking instead of array slicing.
    """
    if not nums:
        return 0
    n = len(nums)
    if n == 1:
        return nums[0]

    def rob_range(start: int, end: int) -> int:
        prev2, prev1 = 0, 0
        for i in range(start, end):
            prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
        return prev1

    return max(rob_range(0, n - 1), rob_range(1, n))
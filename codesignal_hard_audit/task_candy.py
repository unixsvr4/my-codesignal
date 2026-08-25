"""
Solution for: candy
"""

Here is the optimized, production-ready Python 3 solution for the **Candy** task.

### Optimized Solution

```python
def solution(ratings: list[int]) -> int:
    """
    Calculates the minimum number of candies required to distribute among children
    such that higher-rated children receive more candies than their neighbors.

    Time Complexity: O(n) - Single pass over the ratings array.
    Space Complexity: O(1) - Constant auxiliary space usage.
    """
    if not ratings:
        return 0

    total_candies = 1
    up = 0
    down = 0
    peak = 0

    for i in range(1, len(ratings)):
        if ratings[i] > ratings[i - 1]:
            up += 1
            down = 0
            peak = up
            total_candies += 1 + up
        elif ratings[i] == ratings[i - 1]:
            up = 0
            down = 0
            peak = 0
            total_candies += 1
        else:
            up = 0
            down += 1
            # If peak is greater than or equal to down-slope count, 
            # the peak child is already covered by the up-slope.
            total_candies += 1 + down - (1 if peak >= down else 0)

    return total_candies
```

---

### Audit & Optimization Summary

1. **Space Complexity Optimization:**  
   - **Baseline:** Used $O(n)$ space with an array of size $n$ to store candy counts across two sequential passes.
   - **Optimized:** Reduced space complexity to $O(1)$ using a peak/valley slope algorithm that accumulates candy totals in a single pass.

2. **Time Complexity:**  
   - Maintained linear $O(n)$ time complexity while eliminating array allocations and secondary iteration loops.
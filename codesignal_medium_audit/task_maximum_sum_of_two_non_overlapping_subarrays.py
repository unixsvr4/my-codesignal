"""
Solution for: maximum_sum_of_two_non_overlapping_subarrays
"""

Here is the optimized, production-ready Python 3 solution for the task repository.

### Solution

```python
def solution(nums: list[int], l: int, m: int) -> int:
    """Finds the maximum sum of two non-overlapping contiguous subarrays of lengths `l` and `m`.

    Time Complexity: O(N), where N is the length of `nums`. We perform two linear scans over the array.
    Space Complexity: O(1) auxiliary space, utilizing only scalar sliding window variables.
    """
    def max_sum_ordered(len_first: int, len_second: int) -> int:
        sum_first = sum(nums[:len_first])
        sum_second = sum(nums[len_first : len_first + len_second])
        max_first = sum_first
        max_total = max_first + sum_second

        for i in range(len_first + len_second, len(nums)):
            # Slide window for the first subarray
            sum_first += nums[i - len_second] - nums[i - len_second - len_first]
            max_first = max(max_first, sum_first)
            
            # Slide window for the second subarray
            sum_second += nums[i] - nums[i - len_second]
            max_total = max(max_total, max_first + sum_second)

        return max_total

    return max(max_sum_ordered(l, m), max_sum_ordered(m, l))
```

### Audit Key Improvements

1. **Time Complexity:** Reduced from $\mathcal{O}(N^2)$ to $\mathcal{O}(N)$ using a single-pass sliding window technique per ordered configuration.
2. **Space Complexity:** Reduced memory footprint to $\mathcal{O}(1)$ auxiliary space by tracking dynamic running sums instead of allocating prefix sum arrays or taking sub-slices (`sum(nums[i:j])`).
3. **Maintainability:** Helper function `max_sum_ordered` eliminates redundant code logic for checking both orders (`l` before `m` and `m` before `l`).
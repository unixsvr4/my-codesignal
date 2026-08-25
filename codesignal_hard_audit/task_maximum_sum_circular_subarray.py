"""
Solution for: maximum_sum_circular_subarray
"""

Here is the audited and optimized Python 3 solution for the **Maximum Sum Circular Subarray** task.

### Optimized Solution

```python
def solution(nums: list[int]) -> int:
    """Calculates the maximum possible sum of a non-empty circular subarray.

    Time Complexity: O(n) - Performs a single pass through the input array.
    Space Complexity: O(1) - Uses a constant amount of auxiliary memory.
    """
    total_sum = 0
    cur_max = 0
    max_sum = nums[0]
    cur_min = 0
    min_sum = nums[0]

    for x in nums:
        # Standard Kadane's algorithm for maximum subarray sum
        cur_max = max(cur_max + x, x)
        max_sum = max(max_sum, cur_max)

        # Kadane's algorithm variation for minimum subarray sum
        cur_min = min(cur_min + x, x)
        min_sum = min(min_sum, cur_min)

        total_sum += x

    # If all elements are negative, max_sum is the maximum (least negative) single element.
    # total_sum - min_sum would yield 0 (an empty subarray), which is invalid per problem constraints.
    if max_sum < 0:
        return max_sum

    return max(max_sum, total_sum - min_sum)
```

### Key Improvements over Original:
1. **Single-Pass Optimization**: Calculates `max_sum`, `min_sum`, and `total_sum` in a single pass $O(n)$ without creating modified array copies (`[-x for x in nums]`), drastically reducing memory overhead and CPU cycles.
2. **Space Efficiency**: Reduces auxiliary memory footprint from $O(n)$ list allocations down to $O(1)$ scalar variables.
3. **Clarity**: Explicit handling of edge cases (e.g., all negative numbers) with clear logic flow and concise docstrings.
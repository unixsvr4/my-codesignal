"""
Solution for: maximum_subarray_sum_kadane_index_tracking
"""

Here is the optimized Python 3 solution implementing Kadane's algorithm to solve the Maximum Subarray Sum task efficiently.

```python
def solution(nums: list[int]) -> int:
    """
    Finds the maximum sum of a contiguous subarray using Kadane's Algorithm.

    Time Complexity: O(N), where N is the length of `nums`, as it performs a single pass over the array.
    Space Complexity: O(1) auxiliary space, using only a constant amount of extra memory.
    """
    max_current = max_global = nums[0]

    for num in nums[1:]:
        # Decide whether to add the current element to the existing subarray
        # or start a new subarray beginning at the current element.
        max_current = num if num > max_current + num else max_current + num
        
        # Update the global maximum subarray sum found so far.
        if max_current > max_global:
            max_global = max_current

    return max_global
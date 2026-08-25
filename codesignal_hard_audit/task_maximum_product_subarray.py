"""
Solution for: maximum_product_subarray
"""

Here is the optimized Python 3 solution for the **Maximum Product Subarray** task.

```python
def solution(nums: list[int]) -> int:
    """
    Finds the contiguous non-empty subarray with the maximum product.

    Algorithm:
    Uses Dynamic Programming maintaining both the maximum and minimum product
    up to the current position. Tracking the minimum product is essential because
    a negative number multiplied by a minimum (negative) product can yield a 
    new maximum product.

    Time Complexity: O(N) - Single pass through the array of length N.
    Space Complexity: O(1) - Constant auxiliary memory used.

    :param nums: List of integers.
    :return: The maximum product of a contiguous non-empty subarray.
    """
    if not nums:
        return 0

    max_so_far = min_so_far = result = nums[0]

    for num in nums[1:]:
        # If the number is negative, swapping max and min avoids redundant calculations,
        # but evaluating candidates directly is equally optimal and concise.
        curr_max = max_so_far * num
        curr_min = min_so_far * num
        
        max_so_far = max(num, curr_max, curr_min)
        min_so_far = min(num, curr_max, curr_min)
        
        if max_so_far > result:
            result = max_so_far

    return result
```

### Audit Remarks
* **Correctness:** The DP approach correctly handles zero and negative numbers by maintaining both current maximum and minimum products ending at index `i`.
* **Efficiency:** Operates in $O(N)$ linear time complexity and $O(1)$ extra space without creating unnecessary intermediate tuples or lists inside the loop.
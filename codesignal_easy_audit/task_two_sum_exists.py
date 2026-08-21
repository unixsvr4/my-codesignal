"""
Solution for: two_sum_exists
"""

Here is the clean, efficient Python 3 solution for the `twoSumExists` task.

```python
def twoSumExists(nums: list[int], target: int) -> bool:
    """
    Determines if there exist two distinct numbers in nums that add up to target.

    Time Complexity: O(N) - We perform a single pass through the array, with set
                     lookup and insertion taking O(1) average time.
    Space Complexity: O(N) - In the worst case, we store up to N elements in the hash set.
    """
    seen = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            return True
        seen.add(num)
    
    return False
```
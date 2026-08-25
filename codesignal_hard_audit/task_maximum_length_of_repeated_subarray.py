"""
Solution for: maximum_length_of_repeated_subarray
"""

Here is the audit review and optimized solution for the task.

### Audit Summary

* **Original Space Complexity**: $O(m \times n)$ due to maintaining a full 2D DP matrix.
* **Optimization Potential**: Since computing state `dp[i][j]` only depends on `dp[i-1][j-1]` from the previous row, we can reduce the space complexity to $O(\min(m, n))$ using a 1D DP array. By swapping arrays to ensure `nums2` is the shorter array and iterating backwards through `j`, we eliminate the 2D grid overhead entirely.

---

### Optimized Python 3 Solution

```python
def solution(nums1: list[int], nums2: list[int]) -> int:
    """Calculates the maximum length of a repeated subarray in both nums1 and nums2.

    Time Complexity:
        O(m * n), where m = len(nums1) and n = len(nums2). We iterate through
        both arrays in a nested loop.

    Space Complexity:
        O(min(m, n)), as we use a 1D DP array corresponding to the shorter array.
    """
    # Ensure nums2 is the shorter array to minimize auxiliary space usage
    if len(nums1) < len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    dp = [0] * (n + 1)
    max_len = 0

    for i in range(1, m + 1):
        # Traverse backwards to safely update DP array in-place without overwriting previous row values
        for j in range(n, 0, -1):
            if nums1[i - 1] == nums2[j - 1]:
                dp[j] = dp[j - 1] + 1
                if dp[j] > max_len:
                    max_len = dp[j]
            else:
                dp[j] = 0

    return max_len
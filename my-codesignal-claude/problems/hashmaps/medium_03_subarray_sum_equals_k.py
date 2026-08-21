"""
Problem: Count Subarrays With Sum K
Category: Hash Maps | Difficulty: Medium

Given a list of integers (which may include negative numbers) and an
integer k, return the number of contiguous subarrays whose elements sum
exactly to k. Use a running-sum hash map so the solution runs in O(n)
time rather than checking every subarray.

Example:
Input: nums = [1, 1, 1], k = 2
Output: 2
"""


def solve(nums, k):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums, k):
    from collections import defaultdict
    prefix_counts = defaultdict(int)
    prefix_counts[0] = 1
    running_sum = 0
    total = 0
    for x in nums:
        running_sum += x
        total += prefix_counts[running_sum - k]
        prefix_counts[running_sum] += 1
    return total


if __name__ == "__main__":
    assert _reference([1, 1, 1], 2) == 2
    assert _reference([1, 2, 3], 3) == 2
    assert _reference([-1, -1, 1], 0) == 1
    print("All reference checks passed.")

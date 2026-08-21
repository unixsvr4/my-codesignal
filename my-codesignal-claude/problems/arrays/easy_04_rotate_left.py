"""
Problem: Rotate Array Left
Category: Arrays | Difficulty: Easy

Given a list of integers and a non-negative integer k, rotate the list
to the left by k positions and return the result. k may be larger than
the length of the list, in which case it should wrap around.

Example:
Input: nums = [1, 2, 3, 4, 5], k = 2
Output: [3, 4, 5, 1, 2]
"""


def solve(nums, k):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums, k):
    if not nums:
        return []
    k = k % len(nums)
    return nums[k:] + nums[:k]


if __name__ == "__main__":
    assert _reference([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
    assert _reference([1, 2, 3], 3) == [1, 2, 3]
    assert _reference([1, 2, 3], 7) == [2, 3, 1]
    print("All reference checks passed.")

"""
Problem: Max Subarray Sum With One Optional Removal
Category: Arrays | Difficulty: Medium

Given a list of integers, find the maximum possible sum of a contiguous
subarray, where you are allowed to delete at most one element from the
subarray (the subarray must remain non-empty after the deletion). You
do not have to delete anything if it doesn't help.

Example:
Input: [1, -2, 0, 3]
Output: 4
Explanation: take [1, -2, 0, 3], delete the -2, leaving [1, 0, 3] which sums to 4.
"""


def solve(nums):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums):
    # no_deletion[i] = best subarray sum ending at i with no deletion used
    # one_deletion[i] = best subarray sum ending at i with exactly one deletion used
    no_deletion = nums[0]
    one_deletion = float("-inf")
    best = nums[0]
    for x in nums[1:]:
        one_deletion = max(one_deletion + x, no_deletion)
        no_deletion = max(no_deletion + x, x)
        best = max(best, no_deletion, one_deletion)
    return best


if __name__ == "__main__":
    assert _reference([1, -2, 0, 3]) == 4
    assert _reference([1, -2, -2, 3]) == 3
    assert _reference([-1, -1, -1, -1]) == -1
    print("All reference checks passed.")

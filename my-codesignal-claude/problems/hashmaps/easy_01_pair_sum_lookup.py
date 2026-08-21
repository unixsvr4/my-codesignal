"""
Problem: Pair Sum Lookup
Category: Hash Maps | Difficulty: Easy

Given a list of integers and a target value, return the indices of the
two numbers that add up to the target. Assume exactly one valid pair
exists, and you may not use the same element twice.

Example:
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
"""


def solve(nums, target):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:
            return [seen[complement], i]
        seen[x] = i
    return []


if __name__ == "__main__":
    assert _reference([2, 7, 11, 15], 9) == [0, 1]
    assert _reference([3, 2, 4], 6) == [1, 2]
    assert _reference([-3, 4, 3, 90], 0) == [0, 2]
    print("All reference checks passed.")

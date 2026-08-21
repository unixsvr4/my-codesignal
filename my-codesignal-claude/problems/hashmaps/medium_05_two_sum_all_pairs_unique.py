"""
Problem: All Unique Pair Sums
Category: Hash Maps | Difficulty: Medium

Given a list of integers and a target sum, return all unique pairs of
values (as a list of 2-element lists, each sorted ascending, with the
outer list sorted by first element then second) that add up to the
target. Each pair of values should appear at most once even if the
values themselves appear multiple times in the input.

Example:
Input: nums = [1, 3, 2, 2, 4, 0], target = 4
Output: [[0, 4], [1, 3], [2, 2]]
"""


def solve(nums, target):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums, target):
    seen = set()
    pairs = set()
    for x in nums:
        complement = target - x
        if complement in seen:
            pairs.add((min(x, complement), max(x, complement)))
        seen.add(x)
    return sorted([list(p) for p in pairs])


if __name__ == "__main__":
    assert _reference([1, 3, 2, 2, 4, 0], 4) == [[0, 4], [1, 3], [2, 2]]
    assert _reference([1, 1, 1], 2) == [[1, 1]]
    assert _reference([5], 10) == []
    print("All reference checks passed.")

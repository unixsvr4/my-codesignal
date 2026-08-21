"""
Problem: Majority Element
Category: Hash Maps | Difficulty: Easy

Given a list of integers, return the value that appears more than
n // 2 times, where n is the length of the list. It is guaranteed that
such a majority element always exists.

Example:
Input: [2, 2, 1, 1, 1, 2, 2]
Output: 2
"""


def solve(nums):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums):
    from collections import Counter
    counts = Counter(nums)
    return counts.most_common(1)[0][0]


if __name__ == "__main__":
    assert _reference([2, 2, 1, 1, 1, 2, 2]) == 2
    assert _reference([3, 2, 3]) == 3
    assert _reference([1]) == 1
    print("All reference checks passed.")

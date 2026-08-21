"""
Problem: Bounds Clamp Count
Category: Arrays | Difficulty: Easy

Given a list of integers and an inclusive range [low, high], count how
many elements in the list fall within that range.

Example:
Input: nums = [1, 5, 9, 12, 3], low = 3, high = 9
Output: 3
"""


def solve(nums, low, high):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums, low, high):
    return sum(1 for x in nums if low <= x <= high)


if __name__ == "__main__":
    assert _reference([1, 5, 9, 12, 3], 3, 9) == 3
    assert _reference([], 0, 10) == 0
    assert _reference([5, 5, 5], 5, 5) == 3
    print("All reference checks passed.")

"""
Problem: Second Largest Distinct Value
Category: Arrays | Difficulty: Easy

Given a list of integers with at least two distinct values, return the
second largest distinct value in the list. Duplicates of the largest
value do not count as a second value.

Example:
Input: [10, 10, 9, 8]
Output: 9
"""


def solve(nums):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums):
    distinct = set(nums)
    largest = max(distinct)
    distinct.remove(largest)
    return max(distinct)


if __name__ == "__main__":
    assert _reference([10, 10, 9, 8]) == 9
    assert _reference([1, 2, 3, 4, 5]) == 4
    assert _reference([-5, -1, -1, -3]) == -3
    print("All reference checks passed.")

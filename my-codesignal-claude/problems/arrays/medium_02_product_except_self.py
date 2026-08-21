"""
Problem: Product Except Self
Category: Arrays | Difficulty: Medium

Given a list of integers of length n (n >= 2), return a new list where
each position i holds the product of all elements in the original list
except the one at position i. Do this without using division, in O(n)
time.

Example:
Input: [1, 2, 3, 4]
Output: [24, 12, 8, 6]
"""


def solve(nums):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums):
    n = len(nums)
    result = [1] * n

    running = 1
    for i in range(n):
        result[i] = running
        running *= nums[i]

    running = 1
    for i in range(n - 1, -1, -1):
        result[i] *= running
        running *= nums[i]

    return result


if __name__ == "__main__":
    assert _reference([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert _reference([0, 1, 2]) == [2, 0, 0]
    assert _reference([-1, 1, -1, 1]) == [-1, 1, -1, 1]
    print("All reference checks passed.")

"""
Problem: Zero Shift
Category: Arrays | Difficulty: Easy

Given a list of integers, move every 0 to the end of the list while
keeping the relative order of the non-zero elements unchanged. Return
the resulting list (do not worry about true in-place mutation, just
return the correctly ordered list).

Example:
Input: [0, 1, 0, 3, 12]
Output: [1, 3, 12, 0, 0]
"""


def solve(nums):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums):
    non_zero = [x for x in nums if x != 0]
    zero_count = len(nums) - len(non_zero)
    return non_zero + [0] * zero_count


if __name__ == "__main__":
    assert _reference([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert _reference([0, 0, 0]) == [0, 0, 0]
    assert _reference([4, 5, 6]) == [4, 5, 6]
    print("All reference checks passed.")

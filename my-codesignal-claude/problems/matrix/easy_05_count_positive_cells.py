"""
Problem: Count Positive Cells Per Row
Category: Matrix | Difficulty: Easy

Given a 2D list of integers where each row is sorted in non-decreasing
order, return a list containing, for each row, the count of strictly
positive values in that row.

Example:
Input: [[-3, -2, -1, 1, 2], [-1, 0, 3, 4], [-5, -4, -3, -2]]
Output: [2, 2, 0]
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    return [sum(1 for x in row if x > 0) for row in matrix]


if __name__ == "__main__":
    assert _reference([[-3, -2, -1, 1, 2], [-1, 0, 3, 4], [-5, -4, -3, -2]]) == [2, 2, 0]
    assert _reference([[]]) == [0]
    assert _reference([]) == []
    print("All reference checks passed.")

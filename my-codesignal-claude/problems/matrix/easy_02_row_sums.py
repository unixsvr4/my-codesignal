"""
Problem: Row And Column Sums
Category: Matrix | Difficulty: Easy

Given a 2D list of integers (a rectangular matrix), return a tuple of
two lists: the sum of each row, and the sum of each column.

Example:
Input: [[1, 2], [3, 4], [5, 6]]
Output: ([3, 7, 11], [9, 12])
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(col) for col in zip(*matrix)]
    return row_sums, col_sums


if __name__ == "__main__":
    assert _reference([[1, 2], [3, 4], [5, 6]]) == ([3, 7, 11], [9, 12])
    assert _reference([[5]]) == ([5], [5])
    assert _reference([[0, 0], [0, 0]]) == ([0, 0], [0, 0])
    print("All reference checks passed.")

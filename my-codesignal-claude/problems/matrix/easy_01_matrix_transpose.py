"""
Problem: Matrix Transpose
Category: Matrix | Difficulty: Easy

Given a 2D list representing a matrix (not necessarily square), return
its transpose: a new matrix where row i, column j holds the value from
row j, column i of the original.

Example:
Input: [[1, 2, 3], [4, 5, 6]]
Output: [[1, 4], [2, 5], [3, 6]]
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    return [list(row) for row in zip(*matrix)]


if __name__ == "__main__":
    assert _reference([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert _reference([[1]]) == [[1]]
    assert _reference([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    print("All reference checks passed.")

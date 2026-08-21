"""
Problem: Flatten In Row-Major Order
Category: Matrix | Difficulty: Easy

Given a 2D list of integers, return a single flat list containing all
the elements in row-major order (row by row, left to right within each
row).

Example:
Input: [[1, 2], [3, 4], [5, 6]]
Output: [1, 2, 3, 4, 5, 6]
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    flat = []
    for row in matrix:
        flat.extend(row)
    return flat


if __name__ == "__main__":
    assert _reference([[1, 2], [3, 4], [5, 6]]) == [1, 2, 3, 4, 5, 6]
    assert _reference([[1]]) == [1]
    assert _reference([]) == []
    print("All reference checks passed.")

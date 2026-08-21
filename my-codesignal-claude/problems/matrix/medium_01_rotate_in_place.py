"""
Problem: Rotate Matrix In Place
Category: Matrix | Difficulty: Medium

Given an n x n 2D list of integers, rotate it 90 degrees clockwise
in place (mutate the input matrix directly and also return it), using
O(1) extra space beyond the input itself.

Example:
Input: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
    return matrix


if __name__ == "__main__":
    assert _reference([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    assert _reference([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
    assert _reference([[1]]) == [[1]]
    print("All reference checks passed.")

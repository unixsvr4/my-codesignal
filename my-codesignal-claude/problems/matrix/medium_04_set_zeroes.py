"""
Problem: Zero Out Rows And Columns
Category: Matrix | Difficulty: Medium

Given an m x n 2D list of integers, if any cell contains 0, set its
entire row and entire column to 0. Do this using O(1) extra space
beyond the input matrix (you may use the matrix's own first row and
first column as marker storage). Mutate the matrix in place and return
it.

Example:
Input: [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
Output: [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_row_has_zero = any(matrix[0][c] == 0 for c in range(cols))
    first_col_has_zero = any(matrix[r][0] == 0 for r in range(rows))

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0

    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0

    if first_row_has_zero:
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_has_zero:
        for r in range(rows):
            matrix[r][0] = 0

    return matrix


if __name__ == "__main__":
    assert _reference([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    assert _reference([[0, 1], [1, 1]]) == [[0, 0], [0, 1]]
    assert _reference([[1]]) == [[1]]
    print("All reference checks passed.")

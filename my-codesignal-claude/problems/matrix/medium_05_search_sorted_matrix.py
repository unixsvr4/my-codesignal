"""
Problem: Search A Row/Column Sorted Matrix
Category: Matrix | Difficulty: Medium

You are given an m x n 2D list of integers where every row is sorted
ascending left to right, and every column is sorted ascending top to
bottom. Given a target value, return True if the target exists in the
matrix, otherwise False. Solve it in O(m + n) time by starting the
search from the top-right corner.

Example:
Input: matrix = [
    [1, 4, 7, 11],
    [2, 5, 8, 12],
    [3, 6, 9, 16],
], target = 5
Output: True
"""


def solve(matrix, target):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix, target):
    if not matrix or not matrix[0]:
        return False

    rows, cols = len(matrix), len(matrix[0])
    r, c = 0, cols - 1

    while r < rows and c >= 0:
        current = matrix[r][c]
        if current == target:
            return True
        elif current > target:
            c -= 1
        else:
            r += 1

    return False


if __name__ == "__main__":
    sample = [
        [1, 4, 7, 11],
        [2, 5, 8, 12],
        [3, 6, 9, 16],
    ]
    assert _reference(sample, 5) is True
    assert _reference(sample, 13) is False
    assert _reference([[1]], 1) is True
    print("All reference checks passed.")

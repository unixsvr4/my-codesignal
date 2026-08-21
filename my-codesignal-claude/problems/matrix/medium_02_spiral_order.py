"""
Problem: Spiral Order Traversal
Category: Matrix | Difficulty: Medium

Given a 2D list of integers (not necessarily square), return all of its
elements in spiral order: starting at the top-left, moving right across
the top row, down the right column, left across the bottom row, up the
left column, and spiraling inward, until every element has been
visited.

Example:
Input: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    if not matrix or not matrix[0]:
        return []

    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result


if __name__ == "__main__":
    assert _reference([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert _reference([[1, 2, 3, 4]]) == [1, 2, 3, 4]
    assert _reference([[1], [2], [3]]) == [1, 2, 3]
    print("All reference checks passed.")

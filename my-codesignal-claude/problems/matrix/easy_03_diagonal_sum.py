"""
Problem: Diagonal Sum
Category: Matrix | Difficulty: Easy

Given a square 2D list of integers (n x n), return the sum of both
diagonals (the main diagonal from top-left to bottom-right, and the
anti-diagonal from top-right to bottom-left). If n is odd, the center
element is on both diagonals and should only be counted once.

Example:
Input: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Output: 25
Explanation: main diagonal 1+5+9=15, anti-diagonal 3+5+7=15, minus the
shared center 5 counted twice = 25.
"""


def solve(matrix):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(matrix):
    n = len(matrix)
    total = 0
    for i in range(n):
        total += matrix[i][i]
        total += matrix[i][n - 1 - i]
    if n % 2 == 1:
        mid = n // 2
        total -= matrix[mid][mid]
    return total


if __name__ == "__main__":
    assert _reference([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 25
    assert _reference([[1, 2], [3, 4]]) == 10
    assert _reference([[7]]) == 7
    print("All reference checks passed.")

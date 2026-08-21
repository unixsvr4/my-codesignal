"""
Solution for: different_squares
"""

```python
from typing import List


def solution(matrix: List[List[int]]) -> int:
    """Calculates the number of distinct 2x2 submatrices in a given 2D matrix.

    Time Complexity:
        O(N * M) where N is the number of rows and M is the number of columns.
        We iterate through (N - 1) * (M - 1) possible top-left corners of 2x2
        submatrices, performing O(1) tuple creation and set insertion operations.

    Space Complexity:
        O(N * M) to store up to (N - 1) * (M - 1) unique 4-element tuples in the
        hash set.

    Args:
        matrix: A 2D list of integers.

    Returns:
        The total count of unique 2x2 submatrices.
    """
    rows = len(matrix)
    cols = len(matrix[0]) if rows > 0 else 0

    # Quick check for matrices smaller than 2x2
    if rows < 2 or cols < 2:
        return 0

    seen_squares = {
        (
            matrix[i][j],
            matrix[i][j + 1],
            matrix[i + 1][j],
            matrix[i + 1][j + 1],
        )
        for i in range(rows - 1)
        for j in range(cols - 1)
    }

    return len(seen_squares)
```
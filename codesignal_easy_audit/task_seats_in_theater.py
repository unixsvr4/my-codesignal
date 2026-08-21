"""
Solution for: seats_in_theater
"""

```python
def solution(nCols: int, nRows: int, col: int, row: int) -> int:
    """Calculates the number of people sitting strictly behind and to the right

    (including the current column) of a given seat in a theater.

    :param nCols: Total number of columns in the theater.
    :param nRows: Total number of rows in the theater.
    :param col: The 1-based column index of the friend's seat.
    :param row: The 1-based row index of the friend's seat.
    :return: The number of seats/people strictly behind and to the right.

    Time Complexity: O(1) - Simple arithmetic operations executed in constant
    time. Space Complexity: O(1) - No auxiliary space used.
    """
    return (nCols - col + 1) * (nRows - row)
```
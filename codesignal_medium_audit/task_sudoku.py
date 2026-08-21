"""
Solution for: sudoku
"""

An optimized Python 3 solution for the **Sudoku** task.

### Optimized Implementation

```python
def solution(grid: list[list]) -> bool:
    """
    Validates a 9x9 Sudoku board in a single pass using bitwise operations.

    Time Complexity: O(1) - The board size is fixed at 9x9 (81 total cells).
    Space Complexity: O(1) - Uses fixed-size arrays of 9 integers for tracking.

    :param grid: 9x9 list of lists representing the Sudoku board.
    :return: True if the board configuration is valid, False otherwise.
    """
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9

    for r in range(9):
        for c in range(9):
            val = grid[r][c]
            
            # Skip empty cells
            if val == 0 or val == '.':
                continue

            # Convert to integer and create bit position
            num = int(val)
            bit = 1 << num
            box_idx = (r // 3) * 3 + (c // 3)

            # Check if digit was previously seen in the same row, column, or 3x3 box
            if (rows[r] & bit) or (cols[c] & bit) or (boxes[box_idx] & bit):
                return False

            # Mark digit as seen
            rows[r] |= bit
            cols[c] |= bit
            boxes[box_idx] |= bit

    return True
```

### Key Improvements over Reference Code
1. **Single Pass Evaluation:** Instead of iterating over the board 3 separate times (for rows, columns, and boxes), this checks all rules simultaneously in a single nested loop.
2. **Bitmasking Efficiency:** Replaces set creation and list comprehensions with fast, constant-time bitwise operations (`&` and `|`), reducing memory allocations to zero dynamic arrays.
3. **Early Exit:** Terminates instantly on detecting the first duplicate digit, avoiding unnecessary computations.
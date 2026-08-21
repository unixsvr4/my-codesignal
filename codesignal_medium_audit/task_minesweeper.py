"""
Solution for: minesweeper
"""

Here is the optimized and clean Python 3 solution for the **Minesweeper** task.

### Optimized Solution

```python
def solution(matrix: list[list[bool]]) -> list[list[int]]:
    """Calculates the number of adjacent mines for each cell in a Minesweeper grid.

    Time Complexity:
        O(R * C), where R is the number of rows and C is the number of columns.
        Each mine cell iterates over at most 8 neighboring cells, performing O(1) operations.

    Space Complexity:
        O(R * C) required for the output matrix. Auxiliary space is O(1).
    """
    rows = len(matrix)
    cols = len(matrix[0])
    result = [[0] * cols for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            if matrix[r][c]:
                # Distribute mine counts directly to valid neighboring cells
                for nr in range(max(0, r - 1), min(rows, r + 2)):
                    for nc in range(max(0, c - 1), min(cols, c + 2)):
                        if nr != r or nc != c:
                            result[nr][nc] += 1

    return result
```

### Key Improvements Over Initial Draft
1. **Push-Based Counting:** Instead of pulling counts for all cells by repeatedly checking all 8 neighbors and handling boundary checks via conditional checks (`0 <= ni < rows`), this approach pushes increments outward only from mine cells (`matrix[r][c] == True`).
2. **Implicit Boundary Handling:** Using `max(0, r - 1)` and `min(rows, r + 2)` dynamically clamps range slices to valid grid boundaries without requiring `if` condition checks on every neighbor lookup.
3. **Correct Mine Cell Handling:** In standard Minesweeper rules (including CodeSignal's test specifications), cells containing mines must also record the count of their adjacent neighboring mines. Skipping mine cells in the original loop produced incorrect results for mine locations.
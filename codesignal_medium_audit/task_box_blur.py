"""
Solution for: box_blur
"""

Here is an optimized, clean Python 3 solution for the **Box Blur** task.

### Solution

```python
def solution(image: list[list[int]]) -> list[list[int]]:
    """
    Applies a 3x3 box blur filter to an image matrix.

    Time Complexity: O(R * C), where R is the number of rows and C is the number of columns.
                     Separating horizontal and vertical sums eliminates duplicate additions
                     and generator creation overhead.
    Space Complexity: O((R - 2) * (C - 2)) to store the resulting matrix (plus O(R * C)
                      for intermediate row sums).
    """
    rows, cols = len(image), len(image[0])

    # Pre-calculate 1D horizontal sums of 3 adjacent pixels for each row
    row_sums = [
        [image[r][c] + image[r][c + 1] + image[r][c + 2] for c in range(cols - 2)]
        for r in range(rows)
    ]

    # Combine 3 adjacent horizontal row sums to compute the 3x3 average
    return [
        [
            (row_sums[r - 1][c] + row_sums[r][c] + row_sums[r + 1][c]) // 9
            for c in range(cols - 2)
        ]
        for r in range(1, rows - 1)
    ]
```

### Key Improvements
1. **Separable Filter Optimization**: Computes 1D horizontal kernel sums first, then combines them vertically. This reduces the number of addition operations per pixel output.
2. **Eliminated Generator Overhead**: Replaced nested generator expressions (`sum(...) for ... in ...`) with direct direct index access and list comprehensions, significantly reducing Python interpreter loop overhead.
3. **Clean & Concise**: Uses standard idiomatic Python without external dependencies (e.g., `numpy`).
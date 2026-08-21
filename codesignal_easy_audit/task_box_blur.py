"""
Solution for: box_blur
"""

```python
def solution(image: list[list[int]]) -> list[list[int]]:
    """Applies a 3x3 box blur filter to an image represented as a 2D array.

    Time Complexity: O(R * C), where R is the number of rows and C is the number
    of columns in the input image, as we evaluate a constant 3x3 region for
    each cell in the output grid.
    Space Complexity: O((R - 2) * (C - 2)) auxiliary space to store and return
    the resulting blurred image.
    """
    rows, cols = len(image), len(image[0])
    blurred = []

    for r in range(rows - 2):
        row = []
        for c in range(cols - 2):
            # Calculate the sum of the 3x3 grid starting at (r, c)
            square_sum = sum(
                image[r + dr][c + dc] for dr in range(3) for dc in range(3)
            )
            row.append(square_sum // 9)
        blurred.append(row)

    return blurred
```
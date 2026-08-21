"""
Solution for: rotate_image
"""

Here is the audited and optimized Python 3 solution for the **Rotate Image** task.

### Code Signal Task Audit
* **Algorithm Evaluation**: The two-step transformation algorithm—**Transpose** followed by **Row Reversal**—is the standard optimal approach for in-place 90-degree clockwise matrix rotation.
* **Time Complexity**: $\mathcal{O}(n^2)$ operations (visiting each cell a constant number of times).
* **Space Complexity**: $\mathcal{O}(1)$ auxiliary space (modifying the input matrix entirely in-place).

---

### Python 3 Implementation

```python
from typing import List

def solution(matrix: List[List[int]]) -> List[List[int]]:
    """
    Rotates an n x n 2D matrix by 90 degrees clockwise in-place.

    Algorithm:
    1. Transpose the matrix (swap matrix[i][j] with matrix[j][i]).
    2. Reverse each row of the transposed matrix.

    Time Complexity:
        O(n^2): We visit each cell during transposition and row reversal,
        where n is the number of rows/columns.

    Space Complexity:
        O(1): Operations are performed in-place without allocating extra space.

    :param matrix: List[List[int]] - An n x n 2D array of integers.
    :return: List[List[int]] - The rotated matrix.
    """
    n = len(matrix)

    # Step 1: Transpose matrix in-place
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row in-place
    for row in matrix:
        row.reverse()

    return matrix
```
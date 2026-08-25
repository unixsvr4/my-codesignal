"""
Solution for: longest_increasing_path_in_a_matrix
"""

### Audit & Code Review Notes

1. **Recursion Limit Vulnerability**: The original implementation relies on recursive DFS with memoization. In Python, the default recursion limit is 1,000. For an $M \times N$ matrix (e.g., up to $200 \times 200 = 40,000$ cells), a strictly increasing path can exceed this limit and throw a `RecursionError`.
2. **Iterative Dynamic Programming (Optimal Approach)**: By sorting all grid coordinates by their cell values in descending order, we can iteratively fill the DP table. When processing cell $(r, c)$, any valid adjacent neighbor with a strictly greater value is guaranteed to have been processed already. This eliminates recursion overhead completely while keeping runtime performance optimal.

---

### Optimized Python 3 Solution

```python
def solution(matrix: list[list[int]]) -> int:
    """
    Calculates the length of the longest increasing path in an m x n matrix using
    iterative dynamic programming ordered by cell values.

    Time Complexity: O(M * N * log(M * N)) due to sorting the cells, where M is the 
                     number of rows and N is the number of columns.
    Space Complexity: O(M * N) to store cell coordinates and the DP matrix.
    """
    if not matrix or not matrix[0]:
        return 0

    rows, cols = len(matrix), len(matrix[0])
    dp = [[1] * cols for _ in range(rows)]

    # Collect and sort all cells by value in descending order
    cells = [(matrix[r][c], r, c) for r in range(rows) for c in range(cols)]
    cells.sort(reverse=True)

    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    max_path = 0

    for val, r, c in cells:
        current_max = 1
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > val:
                current_max = max(current_max, 1 + dp[nr][nc])
        dp[r][c] = current_max
        if current_max > max_path:
            max_path = current_max

    return max_path
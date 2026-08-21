"""
Solution for: spiral_numbers
"""

### Task Audit & Code Review

**Audit Summary:**
* **Correctness:** The provided reference implementation correctly constructs the $n \times n$ spiral matrix.
* **Code Quality & Readability:** The direction-shifting logic using vector tuples `(0, 1)`, `(1, 0)`, `(0, -1)`, `(-1, 0)` is elegant and standard for grid traversal problems.
* **Optimization Potential:** The logic can be refined to minimize repeated coordinate lookups and make direction turning cleaner and more idiomatic.

---

### Optimized Python 3 Solution

```python
def solution(n: int) -> list[list[int]]:
    """
    Generates an n x n matrix filled with numbers from 1 to n^2 in clockwise spiral order.

    Time Complexity: O(n^2) - Each cell in the n x n grid is visited and populated exactly once.
    Space Complexity: O(n^2) - Output space required to store the n x n matrix (O(1) auxiliary space).
    """
    if n <= 0:
        return []

    matrix = [[0] * n for _ in range(n)]
    
    # Movement directions: Right, Down, Left, Up
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    row, col, dir_idx = 0, 0, 0

    for num in range(1, n * n + 1):
        matrix[row][col] = num
        
        # Calculate next candidate position
        dr, dc = directions[dir_idx]
        next_row, next_col = row + dr, col + dc
        
        # Change direction if next step is out of bounds or cell is already visited
        if not (0 <= next_row < n and 0 <= next_col < n and matrix[next_row][next_col] == 0):
            dir_idx = (dir_idx + 1) % 4
            dr, dc = directions[dir_idx]
            next_row, next_col = row + dr, col + dc

        row, col = next_row, next_col

    return matrix
```
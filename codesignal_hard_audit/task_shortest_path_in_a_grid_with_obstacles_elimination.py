"""
Solution for: shortest_path_in_a_grid_with_obstacles_elimination
"""

An optimized and clean Python 3 solution for **Task 71: Shortest Path in a Grid with Obstacles Elimination**.

### Key Optimizations

1. **Manhattan Distance Shortcut**: If $k \ge m + n - 2$, the maximum possible number of obstacles along any shortest path is less than or equal to $k$. We can immediately return the Manhattan distance $(m + n - 2)$ without running BFS.
2. **2D Visited Array**: Instead of using a set of tuples `(row, col, remaining_k)` which incurs hashing overhead, we maintain a 2D matrix `visited[r][c]` storing the *maximum remaining eliminations* seen when reaching cell `(r, c)`. If we reach `(r, c)` with `rem_k <= visited[r][c]`, we skip it as a strictly sub-optimal state.
3. **Early Exit**: Check if the neighbor is the destination cell right before enqueuing to terminate early.

---

### Python 3 Solution

```python
from collections import deque

def solution(grid: list[list[int]], k: int) -> int:
    """
    Finds the minimum number of steps to traverse an m x n grid with at most k obstacle eliminations.

    Time Complexity: O(m * n * min(k, m + n))
        At most min(k, m + n) elimination states are processed per cell (r, c).
        The early-exit shortcut caps k effectively at O(m + n).

    Space Complexity: O(m * n)
        The queue and visited matrix use space proportional to grid size m * n.
    """
    m, n = len(grid), len(grid[0])

    # Base case: 1x1 grid requires 0 steps
    if m == 1 and n == 1:
        return 0

    # Shortcut: If k is large enough, we can traverse via the shortest Manhattan path
    if k >= m + n - 2:
        return m + n - 2

    # visited[r][c] stores the maximum remaining eliminations upon visiting (r, c)
    visited = [[-1] * n for _ in range(m)]
    visited[0][0] = k

    # Queue stores tuples of (row, col, steps, remaining_k)
    queue = deque([(0, 0, 0, k)])

    while queue:
        r, c, steps, rem_k = queue.popleft()

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc

            if 0 <= nr < m and 0 <= nc < n:
                next_k = rem_k - grid[nr][nc]

                # Process state only if it offers strictly more eliminations than previous visits
                if next_k > visited[nr][nc]:
                    if nr == m - 1 and nc == n - 1:
                        return steps + 1

                    visited[nr][nc] = next_k
                    queue.append((nr, nc, steps + 1, next_k))

    return -1
"""
Solution for: swim_in_rising_water
"""

Here is the optimized and audited Python 3 solution for the **Swim in Rising Water** task.

### Audit Summary & Optimization Notes
1. **Algorithm Choice**: Modified Dijkstra's Algorithm / Min-Heap Priority Queue. Since edge weights depend on the maximum node height along a path, greedily expanding the path with the smallest required elevation guarantees finding the optimal path first.
2. **Performance Optimization**: Replaced the `set` of coordinate tuples `(r, c)` with a 2D boolean array (`visited`). Lookups and insertions in a 2D list avoid tuple allocation overhead and hash calculations, offering better cache locality and faster execution in Python.

---

### Optimized Solution

```python
import heapq

def solution(grid: list[list[int]]) -> int:
    """
    Finds the least time needed to swim from the top-left to the bottom-right corner of an n x n grid.

    Time Complexity: O(n^2 * log(n))
        - There are at most n^2 cells pushed to and popped from the priority queue.
        - Each heap operation takes O(log(n^2)) = O(log(n)) time.

    Space Complexity: O(n^2)
        - O(n^2) space used by the priority queue and the 2D boolean array for tracking visited cells.
    """
    n = len(grid)
    
    # Priority queue stores tuples of (current_max_water_level, row, col)
    pq = [(grid[0][0], 0, 0)]
    
    # 2D list for O(1) visited checks without tuple hash overhead
    visited = [[False] * n for _ in range(n)]
    visited[0][0] = True

    while pq:
        t, r, c = heapq.heappop(pq)
        
        # Target reached; return the minimum required time
        if r == n - 1 and c == n - 1:
            return t
        
        # Explore 4-directional neighbors
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                visited[nr][nc] = True
                heapq.heappush(pq, (max(t, grid[nr][nc]), nr, nc))
                
    return -1
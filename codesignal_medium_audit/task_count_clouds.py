"""
Solution for: count_clouds
"""

Here is an optimized, production-ready Python 3 solution for the **Count Clouds** task.

### Optimized Solution

```python
from collections import deque

def solution(skyMap):
    """
    Counts the number of 4-directionally connected clouds ('1's) in a 2D sky map.

    Time Complexity:
        O(R * C) where R is the number of rows and C is the number of columns.
        Every cell in the grid is visited a constant number of times.

    Space Complexity:
        O(min(R, C)) auxiliary space for the BFS queue at peak breadth.
        O(R * C) total space to create a mutable working copy of the grid.
    """
    if not skyMap or not skyMap[0]:
        return 0

    rows, cols = len(skyMap), len(skyMap[0])
    # Create a local mutable copy to avoid mutating input and handle both List[str] and List[List[str]]
    grid = [list(row) for row in skyMap]
    clouds = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                clouds += 1
                grid[r][c] = '0'  # Mark as visited
                queue = deque([(r, c)])
                
                # Perform BFS to discover all connected cloud tiles
                while queue:
                    curr_r, curr_c = queue.popleft()
                    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        nr, nc = curr_r + dr, curr_c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                            grid[nr][nc] = '0'  # Mark visited prior to enqueueing to avoid duplicates
                            queue.append((nr, nc))

    return clouds
```

### Key Improvements over original implementation:
1. **Recursion Safety:** Replaced recursive DFS with iterative Breadth-First Search (BFS) using `collections.deque`. Python has a maximum recursion depth limit (~1000), which causes recursive DFS to fail on larger or winding grid components (`RecursionError`).
2. **Space Efficiency:** Instead of maintaining a separate $O(R \times C)$ boolean `visited` matrix, cloud cells are marked in-place on a local copy of the grid as soon as they are enqueued.
3. **Queue Optimization:** Updating cell values (`'0'`) upon enqueueing rather than dequeueing prevents duplicate nodes from entering the queue, keeping memory consumption low ($O(\min(R, C))$ queue size max).
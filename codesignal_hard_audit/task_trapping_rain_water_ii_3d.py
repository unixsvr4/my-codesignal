"""
Solution for: trapping_rain_water_ii_3d
"""

Here is the optimized, production-ready Python 3 solution for **Trapping Rain Water II (3D)**.

### Optimized Python 3 Solution

```python
import heapq

def solution(heightMap: list[list[int]]) -> int:
    """
    Calculates the total volume of trapped water in a 3D elevation map.

    Algorithm:
    Uses a priority queue (min-heap) initialized with all boundary cells. 
    It expands inward by always processing the lowest boundary cell first,
    maintaining the effective water level (max height encountered so far along 
    the path from the outer boundary).

    Time Complexity: O(M * N * log(M * N))
        - M and N are the grid dimensions.
        - Each cell is added and removed from the priority queue at most once.
    Space Complexity: O(M * N)
        - Required for the `visited` grid tracking matrix and the min-heap.
    """
    if not heightMap or not heightMap[0]:
        return 0

    m, n = len(heightMap), len(heightMap[0])
    
    # Grids smaller than 3x3 have no inner cells to hold water
    if m < 3 or n < 3:
        return 0

    visited = [[False] * n for _ in range(m)]
    heap = []

    # Insert boundary cells into heap directly O(M + N)
    for i in range(m):
        heap.append((heightMap[i][0], i, 0))
        heap.append((heightMap[i][n - 1], i, n - 1))
        visited[i][0] = True
        visited[i][n - 1] = True

    for j in range(1, n - 1):
        heap.append((heightMap[0][j], 0, j))
        heap.append((heightMap[m - 1][j], m - 1, j))
        visited[0][j] = True
        visited[m - 1][j] = True

    heapq.heapify(heap)

    trapped_water = 0
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

    while heap:
        height, r, c = heapq.heappop(heap)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                visited[nr][nc] = True
                neighbor_height = heightMap[nr][nc]

                # Accumulate trapped water if current effective height exceeds neighbor height
                if height > neighbor_height:
                    trapped_water += height - neighbor_height

                # Push the neighbor cell with updated effective height boundary
                heapq.heappush(heap, (max(height, neighbor_height), nr, nc))

    return trapped_water
```

### Key Audit & Performance Improvements
1. **Early Exit Optimization**: Added an early check (`if m < 3 or n < 3: return 0`). A matrix smaller than 3×3 consists entirely of boundary cells and cannot trap water.
2. **Linear Heap Construction**: Populates boundary cells directly without iterating over the inner grid with conditional checks (`if i == 0...`). Uses `heapq.heapify()` to convert boundary cells to a min-heap in $O(M + N)$ time instead of individual pushes.
3. **Tuples over Lists for Constants**: Replaced `directions` with an immutable tuple structure for slightly better iteration overhead in Python loops.
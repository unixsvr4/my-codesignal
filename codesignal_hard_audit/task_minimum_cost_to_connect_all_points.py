"""
Solution for: minimum_cost_to_connect_all_points
"""

### Code Audit & Assessment

#### Key Issues in the Original Solution
1. **Suboptimal Time Complexity for Dense Graphs**: The original implementation uses Prim's algorithm with a min-heap (priority queue). Since the graph is fully connected (dense graph with $E = \Theta(V^2)$ edges), pushing and popping from the min-heap results in $O(N^2 \log N)$ time complexity.
2. **Unnecessary Memory Overhead**: In the worst-case scenario, the priority queue can accumulate up to $O(N^2)$ entries, increasing spatial overhead needlessly.

#### Optimization Strategy
For dense graphs where $E \approx V^2$, **Prim's algorithm without a binary heap** runs in **$O(N^2)$ time** and **$O(N)$ space**, which is asymptotically optimal.
- In each step, we linearly scan the `min_dist` array to select the next unvisited vertex with the minimum connection cost in $O(N)$ time.
- We then update the minimum distances to all remaining unvisited vertices in $O(N)$ time.
- Performing this $N$ times yields total execution time $O(N^2)$ with minimal memory footprint and fast loop iterations in Python.

---

### Optimized Python 3 Solution

```python
def solution(points: list[list[int]]) -> int:
    """Calculates the minimum cost to connect all 2D points using Manhattan distance.

    Implements Prim's Algorithm optimized for dense graphs.

    Time Complexity: O(N^2), where N is the number of points.
                     Each of the N steps performs a linear scan to select the minimum
                     distance node and update adjacent unvisited nodes.
    Space Complexity: O(N), for the tracking arrays `min_dist` and `visited`.

    :param points: List of [x, y] integer coordinates.
    :return: Total minimum cost to connect all points (Minimum Spanning Tree weight).
    """
    n = len(points)
    if n <= 1:
        return 0

    min_dist = [float('inf')] * n
    visited = [False] * n

    # Start MST from the first point (node 0)
    min_dist[0] = 0
    total_cost = 0

    for _ in range(n):
        # Step 1: Find the unvisited node with the smallest edge weight to the MST
        u = -1
        curr_min = float('inf')
        for i in range(n):
            if not visited[i] and min_dist[i] < curr_min:
                curr_min = min_dist[i]
                u = i

        # Include node u in the MST
        visited[u] = True
        total_cost += curr_min

        # Step 2: Update distances to remaining unvisited nodes
        u_x, u_y = points[u]
        for v in range(n):
            if not visited[v]:
                dist = abs(u_x - points[v][0]) + abs(u_y - points[v][1])
                if dist < min_dist[v]:
                    min_dist[v] = dist

    return total_cost
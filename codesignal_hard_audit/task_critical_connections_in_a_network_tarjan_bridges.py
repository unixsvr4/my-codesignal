"""
Solution for: critical_connections_in_a_network_tarjan_bridges
"""

### Quality Assurance Audit & Review

#### Audit Summary
* **Algorithm Correctness**: The implementation correctly uses Tarjan's Bridge-Finding Algorithm ($O(V + E)$) to identify critical connections in an undirected graph.
* **Potential Failure Points**:
  * **Recursion Depth Limit**: For large inputs ($n \ge 1,000$), Python's default recursion limit (`1000`) will raise a `RecursionError`. We must explicitly set `sys.setrecursionlimit`.
  * **Performance Overhead**: Using `defaultdict(list)` incurs unnecessary lookup overhead compared to a pre-allocated fixed-size adjacency list `[[] for _ in range(n)]`.

---

### Optimized Python 3 Solution

```python
import sys

# Expand recursion depth to handle linear/path graph structures up to N = 10^5
sys.setrecursionlimit(10**6)

def solution(n: int, connections: list[list[int]]) -> list[list[int]]:
    """
    Finds all critical connections (bridges) in an undirected network using Tarjan's Algorithm.

    Time Complexity: O(V + E)
        - Graph construction takes O(E).
        - DFS visits each vertex once and traverses each edge twice, taking O(V + E).
        Total Time: O(V + E) where V = n and E = len(connections).

    Space Complexity: O(V + E)
        - Adjacency list storage takes O(V + E).
        - Discovery times ('disc') and low-link values ('low') arrays take O(V).
        - Recursion stack in the worst-case (skewed graph) takes O(V).
        Total Space: O(V + E).
    """
    # Pre-allocate adjacency list for optimal memory layout and performance
    graph = [[] for _ in range(n)]
    for u, v in connections:
        graph[u].append(v)
        graph[v].append(u)

    disc = [-1] * n
    low = [-1] * n
    time_step = 0
    bridges = []

    def dfs(node: int, parent: int) -> None:
        nonlocal time_step
        disc[node] = low[node] = time_step
        time_step += 1

        for neighbor in graph[node]:
            if neighbor == parent:
                continue

            if disc[neighbor] != -1:
                # Back-edge found: update low-link value with discovery time of neighbor
                low[node] = min(low[node], disc[neighbor])
            else:
                # Forward tree-edge: recursively explore
                dfs(neighbor, node)
                low[node] = min(low[node], low[neighbor])
                
                # If low-link value of neighbor is strictly greater than node's discovery time,
                # then (node, neighbor) is a critical bridge.
                if low[neighbor] > disc[node]:
                    bridges.append([node, neighbor])

    # Cover disconnected graph components
    for i in range(n):
        if disc[i] == -1:
            dfs(i, -1)

    return bridges
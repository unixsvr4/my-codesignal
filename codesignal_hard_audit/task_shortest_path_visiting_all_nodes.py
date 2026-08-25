"""
Solution for: shortest_path_visiting_all_nodes
"""

Here is an enterprise-grade review and optimized Python 3 solution for **Shortest Path Visiting All Nodes**.

### Code Audit & Key Considerations
1. **Edge Case Handling**: For a graph with a single node ($N=1$), the shortest path length is `0`. The algorithm handles this cleanly.
2. **State Representation**: The graph traversal state is uniquely identified by `(current_node, visited_nodes_mask)`. Because $N$ is typically small ($N \le 12$), bitmasking represents the subset of visited nodes efficiently.
3. **Performance Optimization**: Replacing Python's hash-set (`visited = set(...)`) with a 2D boolean lookup array (`visited[node][mask]`) significantly improves execution speed and reduces GC overhead.
4. **Early Termination**: Checking whether `new_mask == target` during neighbor expansion allows immediate return, saving redundant queue operations.

---

### Optimized Python 3 Solution

```python
from collections import deque

def solution(graph: list[list[int]]) -> int:
    """
    Finds the minimum path length to visit all nodes in an undirected graph.

    Time Complexity:
        O(N * 2^N) - There are N * 2^N total possible states (node, bitmask).
        Each state is processed at most once across all BFS branches.

    Space Complexity:
        O(N * 2^N) - Memory required for the queue and the visited tracking table.

    :param graph: Adjacency list representation of the graph.
    :return: Minimum edge count to visit all nodes.
    """
    n = len(graph)
    if n <= 1:
        return 0

    target_mask = (1 << n) - 1
    
    # visited[node][mask] tracks whether state (node, mask) has been reached
    visited = [[False] * (1 << n) for _ in range(n)]
    queue = deque()

    # Initialize BFS from all nodes simultaneously
    for i in range(n):
        initial_mask = 1 << i
        queue.append((i, initial_mask, 0))
        visited[i][initial_mask] = True

    while queue:
        node, mask, dist = queue.popleft()

        for neighbor in graph[node]:
            next_mask = mask | (1 << neighbor)

            # Early return upon visiting all nodes
            if next_mask == target_mask:
                return dist + 1

            if not visited[neighbor][next_mask]:
                visited[neighbor][next_mask] = True
                queue.append((neighbor, next_mask, dist + 1))

    return 0
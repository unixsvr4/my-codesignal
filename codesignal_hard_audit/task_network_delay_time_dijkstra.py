"""
Solution for: network_delay_time_dijkstra
"""

Here is an audit of the provided code along with an optimized, production-ready Python 3 implementation.

### Audit Summary
1. **Distance Data Structure**: Initializing `dist` as a 1-indexed list `[float('inf')] * (n + 1)` instead of a hash map (`dict`) provides $O(1)$ fast array indexing and lower memory overhead.
2. **Type Annotations & Cleanliness**: Added standard Python type hints and clean standard-library usage (`collections.defaultdict` and `heapq`).
3. **Correctness**: Dijkstra's algorithm correctly handles non-negative edge weights and lazy deletion of outdated heap entries (`d > dist[u]`).

---

### Optimized Solution

```python
import heapq
from collections import defaultdict

def solution(times: list[list[int]], n: int, k: int) -> int:
    """
    Calculates the minimum time for all n nodes to receive a signal originating from node k.

    Time Complexity:
        O(E * log V), where E is the number of edges in `times` and V is the number of nodes `n`.
        Each edge insertion/deletion in the priority queue takes O(log V) time.

    Space Complexity:
        O(V + E) for storing the adjacency list graph representation, distance list, 
        and the min-heap priority queue.
    """
    # Build adjacency list: u -> list of (v, weight)
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    # Distance list for 1-indexed nodes initialized to infinity
    dist = [float('inf')] * (n + 1)
    dist[k] = 0

    # Priority queue stores tuples of (distance, node)
    pq = [(0, k)]

    while pq:
        d, u = heapq.heappop(pq)

        # Skip stale entries where a shorter path to u was already processed
        if d > dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = d + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))

    # The result is the maximum shortest-path distance among nodes 1 to n
    max_dist = max(dist[1:])
    return max_dist if max_dist != float('inf') else -1
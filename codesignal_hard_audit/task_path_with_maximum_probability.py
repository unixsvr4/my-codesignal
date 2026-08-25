"""
Solution for: path_with_maximum_probability
"""

An audit of the task implementation confirms that the core approach uses Dijkstra's algorithm adapted for finding the maximum path product (probability). Since edge probabilities $p \in [0, 1]$, multiplying probabilities is monotonically non-increasing ($p_{new} \le p_{curr}$), guaranteeing that Dijkstra's greedy selection property holds.

### Code Audit & Key Improvements
1. **Stale Node Skipping (`continue` Optimization):** Added `if curr_prob < max_prob[curr_node]: continue`. Without this check, outdated entries popped from the max-heap would unnecessarily iterate through their neighbors, causing performance degradation on dense graphs.
2. **List-based Adjacency Graph:** Replaced `defaultdict(list)` with a fixed-size list of lists `[[] for _ in range(n)]`, which avoids hash map overhead and improves lookup times in Python.
3. **Clean Code Structure:** Explicit variable naming and typed parameters aligned with standard enterprise Python QA guidelines.

---

### Optimized Python 3 Solution

```python
import heapq

def solution(n: int, edges: list[list[int]], succProb: list[float], start: int, end: int) -> float:
    """
    Finds the maximum success probability path from `start` to `end` in an undirected weighted graph.

    Time Complexity: O(E * log V) where V = n (nodes) and E = len(edges).
        - Graph construction takes O(E) time.
        - In the worst case, each edge relaxation pushes an element to the priority queue.
        - Priority queue operations (push/pop) take O(log V) time.

    Space Complexity: O(V + E)
        - O(V + E) for the adjacency list representation of the graph.
        - O(V) for the `max_prob` tracking array.
        - O(E) bound for the priority queue in the worst case.
    """
    # Build adjacency list: node -> list of (neighbor, edge_probability)
    graph = [[] for _ in range(n)]
    for (u, v), p in zip(edges, succProb):
        graph[u].append((v, p))
        graph[v].append((u, p))

    # Priority queue stores (-probability, node) to simulate a max-heap
    pq = [(-1.0, start)]
    max_prob = [0.0] * n
    max_prob[start] = 1.0

    while pq:
        neg_prob, curr = heapq.heappop(pq)
        curr_prob = -neg_prob

        # Target node reached; first extraction guarantees maximum probability
        if curr == end:
            return curr_prob

        # Skip stale entries with probabilities lower than already recorded max
        if curr_prob < max_prob[curr]:
            continue

        for neighbor, edge_prob in graph[curr]:
            next_prob = curr_prob * edge_prob
            if next_prob > max_prob[neighbor]:
                max_prob[neighbor] = next_prob
                heapq.heappush(pq, (-next_prob, neighbor))

    return 0.0
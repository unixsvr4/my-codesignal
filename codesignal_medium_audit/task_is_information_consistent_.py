"""
Solution for: is_information_consistent_
"""

### Code Audit & Vulnerability Analysis

In the candidate's implementation, `visited` and `stack` sets were initialized locally inside `has_cycle(start)`. Re-running DFS from every node without maintaining a global state caused nodes to be re-visited multiple times across different entry points. This elevated the worst-case time complexity to **$O(V \cdot (V + E))$**. Additionally, using deep recursion in Python exposes the execution environment to potential `RecursionError` exceptions when handling large DAG structures or deep chains.

---

### Optimized Python 3 Solution

The optimal solution uses **Kahn's Algorithm (Topological Sort via In-Degree BFS)** to detect directed cycles in $O(V + E)$ time iteratively, eliminating recursion depth overhead.

```python
from collections import defaultdict, deque

def solution(parent: list, child: list) -> bool:
    """
    Determines if parent-child relationships are consistent (i.e., contain no cycles).
    
    Uses Kahn's algorithm (topological sorting) to verify whether the directed graph 
    is a Directed Acyclic Graph (DAG).

    Time Complexity:
        O(V + E), where V is the number of unique individuals and E is the number 
        of parent-child statements. Each node and edge is processed at most once.

    Space Complexity:
        O(V + E) for storing the adjacency list, in-degree counts, and processing queue.
    """
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    all_nodes = set()

    for p, c in zip(parent, child):
        graph[p].append(c)
        in_degree[c] += 1
        all_nodes.add(p)
        all_nodes.add(c)

    # Queue nodes with zero in-degree (ancestors with no parents recorded)
    queue = deque([node for node in all_nodes if in_degree[node] == 0])
    processed_count = 0

    while queue:
        curr = queue.popleft()
        processed_count += 1
        
        for neighbor in graph[curr]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If all unique nodes were processed, no cycle exists
    return processed_count == len(all_nodes)
```
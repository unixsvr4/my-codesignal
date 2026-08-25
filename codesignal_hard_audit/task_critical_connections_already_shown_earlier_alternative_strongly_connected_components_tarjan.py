"""
Solution for: critical_connections_already_shown_earlier_alternative_strongly_connected_components_tarjan
"""

Here is the audited and optimized Python 3 solution for finding **Strongly Connected Components (SCCs)** using Tarjan's algorithm.

### Key Improvements Made:
1. **Adjacency List Optimization**: Replaced `defaultdict(list)` with a fixed-size list of lists (`[[] for _ in range(n)]`), which offers faster lookups and significantly reduced memory overhead.
2. **Recursion Limit Guard**: Added `sys.setrecursionlimit` dynamically scaled to $N$ to prevent `RecursionError` on large or deep graphs (e.g., linear chain graphs where $N \ge 10^3$).
3. **Type Annotations & Clean Structure**: Added type hints and followed PEP 8 standard conventions for backend maintainability.

---

### Optimized Python 3 Solution

```python
import sys

def solution(n: int, connections: list[list[int]]) -> list[list[int]]:
    """
    Finds all Strongly Connected Components (SCCs) in a directed graph using Tarjan's algorithm.

    Time Complexity:
        O(V + E) - where V = n (vertices) and E = len(connections) (edges).
        Each vertex and edge is visited a constant number of times.

    Space Complexity:
        O(V + E) - required for storing the adjacency list, recursion stack, call stack,
        and tracking arrays (indices, lowlink, and on_stack).
    """
    # Increase recursion depth to safely handle deep/linear graph traversals
    if n > 1000:
        sys.setrecursionlimit(max(2000, n + 500))

    # Construct adjacency list using fixed-size lists for better runtime efficiency
    graph = [[] for _ in range(n)]
    for u, v in connections:
        graph[u].append(v)

    index = 0
    indices = [-1] * n
    lowlink = [0] * n
    on_stack = [False] * n
    stack = []
    sccs = []

    def strongconnect(v: int) -> None:
        nonlocal index
        indices[v] = lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack[v] = True

        for w in graph[v]:
            if indices[w] == -1:
                # Successor w has not yet been visited; recurse on it
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                # Successor w is in the current stack and hence in the current SCC
                lowlink[v] = min(lowlink[v], indices[w])

        # If v is a root node, pop the stack and generate an SCC
        if lowlink[v] == indices[v]:
            scc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                scc.append(w)
                if w == v:
                    break
            sccs.append(scc)

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)

    return sccs
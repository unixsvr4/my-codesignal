"""
Solution for: reconstruct_itinerary
"""

Here is an audit of the provided code along with an optimized, production-ready implementation.

---

### Code Review & Audit Notes

1. **Algorithmic Correctness**:
   - The task requires finding an **Eulerian Path** in a directed graph starting from `"JFK"`, with a greedy preference for lexicographically smaller airport codes.
   - Using **Hierholzer's Algorithm** is the optimal choice for this problem.

2. **Recursion Limit (Potential Bug)**:
   - The original solution uses a recursive Depth-First Search (DFS). In environments like CodeSignal or LeetCode with up to $3,000$ tickets, recursive calls can exceed Python's default recursion depth (`sys.getrecursionlimit() = 1000`), raising a `RecursionError`.

3. **Optimization**:
   - An **iterative stack-based implementation** eliminates function call overhead and recursion limit risks while retaining the exact logic and efficiency.

---

### Optimized Python 3 Solution

```python
from collections import defaultdict


def solution(tickets: list[list[str]]) -> list[str]:
    """Reconstructs an itinerary in lexical order starting from 'JFK' using all tickets.

    Employs an iterative version of Hierholzer's algorithm to find an Eulerian
    path.

    Time Complexity: O(E log E), where E is the number of tickets. Sorting all
    destination lists dominates the time complexity. Traversing each edge takes
    O(E).
    Space Complexity: O(E + V), where E is the number of tickets and V is the
    number of unique airports, used to store the graph adjacent lists and the
    path stack.
    """
    graph = defaultdict(list)

    # Sort in reverse lexical order so that graph[src].pop() retrieves
    # the lexicographically smallest target first in O(1) time.
    for src, dst in sorted(tickets, reverse=True):
        graph[src].append(dst)

    stack = ["JFK"]
    route = []

    while stack:
        curr = stack[-1]
        if graph[curr]:
            stack.append(graph[curr].pop())
        else:
            route.append(stack.pop())

    return route[::-1]
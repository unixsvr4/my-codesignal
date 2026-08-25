"""
Solution for: sum_of_distances_in_tree
"""

Here is the audited, optimized Python 3 solution for **Sum of Distances in Tree**. 

### Optimized Python 3 Solution

```python
def solution(n: int, edges: list[list[int]]) -> list[int]:
    """Calculates the sum of distances from each node to all other nodes in an undirected tree.

    Time Complexity: O(N) - Linear scan to construct the graph and perform tree traversals.
    Space Complexity: O(N) - Storage for adjacency lists, parent array, traversal order, and DP arrays.
    """
    if n == 1:
        return [0]

    # Build adjacency list
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    count = [1] * n
    res = [0] * n
    parent = [-1] * n
    order = []
    
    # 1. Top-down traversal to establish root-to-leaf topological order and parent links.
    #    Iterative stack eliminates Python recursion depth limits (RecursionError).
    stack = [0]
    while stack:
        node = stack.pop()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor != parent[node]:
                parent[neighbor] = node
                stack.append(neighbor)

    # 2. Bottom-up pass (Post-order DP): compute subtree sizes and initial root (node 0) distance sum
    for node in reversed(order):
        p = parent[node]
        if p != -1:
            count[p] += count[node]
            res[p] += res[node] + count[node]

    # 3. Top-down pass (Pre-order DP / Rerooting): propagate distance sums from parent to children
    for node in order:
        p = parent[node]
        if p != -1:
            res[node] = res[p] - count[node] + (n - count[node])

    return res
```

### Audit & Optimization Notes

1. **Elimination of Recursion Overhead**:
   - The original code relies on double DFS recursive functions (`dfs1` and `dfs2`), which will fail with a `RecursionError` on linear tree graphs where $N \ge 1000$.
   - Replacing recursive DFS with iterative tree order traversal (`stack`) ensures safe $O(N)$ execution regardless of tree depth.

2. **Adjacency Representation**:
   - Replaced `collections.defaultdict(list)` with a fixed-size pre-allocated Python `list` of lists `[[] for _ in range(n)]`, reducing lookup overhead and memory footprint.

3. **Time & Space Complexity**:
   - **Time Complexity:** $O(N)$ — Exactly three non-nested linear passes ($O(N)$ graph build, $O(N)$ order collection, $O(N)$ DP passes).
   - **Space Complexity:** $O(N)$ — Storage for arrays `graph`, `count`, `res`, `parent`, and `order`.
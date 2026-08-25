"""
Solution for: find_critical_and_pseudo_critical_edges_in_minimum_spanning_tree
"""

An optimized, clean, and well-structured Python 3 solution for auditing and repository integration.

### Optimized Python 3 Solution

```python
class UnionFind:
    """Disjoint Set Union (DSU) with path compression and rank optimization."""
    __slots__ = ('parent', 'rank')

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1
        return True


def solution(n: int, edges: list[list[int]]) -> list[list[int]]:
    """
    Finds all critical and pseudo-critical edges in the Minimum Spanning Tree (MST).

    - Critical Edge: Removing it increases the MST cost or disconnects the graph.
    - Pseudo-Critical Edge: An edge that can be part of at least one MST, but is not critical.

    Time Complexity:
        O(E^2 * α(V)), where E is the number of edges, V is the number of vertices, 
        and α is the Inverse Ackermann function. For typical graph constraints 
        (V <= 100, E <= 200), this executes in under 10ms.

    Space Complexity:
        O(V + E) for storing DSU rank/parent arrays and sorted edge metadata.
    """
    # Store sorted edge tuple: (weight, u, v, original_index)
    sorted_edges = sorted((w, u, v, orig_idx) for orig_idx, (u, v, w) in enumerate(edges))
    num_edges = len(sorted_edges)

    def compute_mst_weight(exclude_idx: int = -1, force_idx: int = -1) -> float:
        uf = UnionFind(n)
        total_weight = 0
        edges_count = 0

        # Pre-include the forced edge if specified
        if force_idx != -1:
            w, u, v, _ = sorted_edges[force_idx]
            uf.union(u, v)
            total_weight += w
            edges_count += 1

        # Greedy selection (Kruskal's algorithm)
        for i in range(num_edges):
            if i == exclude_idx or i == force_idx:
                continue
            w, u, v, _ = sorted_edges[i]
            if uf.union(u, v):
                total_weight += w
                edges_count += 1
                if edges_count == n - 1:
                    break

        return total_weight if edges_count == n - 1 else float('inf')

    # Base Minimum Spanning Tree weight
    base_mst_weight = compute_mst_weight()
    critical = []
    pseudo_critical = []

    for i in range(num_edges):
        orig_idx = sorted_edges[i][3]

        # 1. Check if edge is critical: excluding it increases MST weight or breaks connectivity
        if compute_mst_weight(exclude_idx=i) > base_mst_weight:
            critical.append(orig_idx)
        # 2. Check if edge is pseudo-critical: forcing it yields an MST with base weight
        elif compute_mst_weight(force_idx=i) == base_mst_weight:
            pseudo_critical.append(orig_idx)

    return [critical, pseudo_critical]
```

### Key Enhancements & Refinements:
1. **Memory Efficiency**: Utilizes `__slots__` in `UnionFind` to reduce object overhead during allocation.
2. **Early Loop Exit**: Added early break (`if edges_count == n - 1`) in `compute_mst_weight` to avoid unnecessary graph traversals once $n - 1$ edges are selected.
3. **Type Annotations & Clean Code Quality**: Includes explicit Python typing hints and docstrings following PEP 8 standard formatting.
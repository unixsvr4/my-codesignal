"""
Solution for: optimize_water_distribution_in_a_village
"""

### Code Audit & Assessment

The provided solution uses **Prim's Algorithm** with a virtual node `0` to model building wells as edges from node `0` to house `i`. While logically correct, it has a few areas for optimization in Python:

1. **Overhead of `heapq` in Python:** Push/pop operations in Python's `heapq` module run in interpreted Python code. 
2. **Kruskal's Algorithm with `list.sort()`:** Using Kruskal's algorithm with Disjoint Set Union (DSU) allows us to leverage Python's built-in Timsort (`list.sort()`), which is implemented in C and runs substantially faster for graph edge processing.
3. **Early Termination:** With $n + 1$ total nodes (houses $1 \dots n$ plus virtual node $0$), a Minimum Spanning Tree (MST) requires exactly $n$ edges. Terminating as soon as $n$ edges are added avoids processing remaining edges.

---

### Optimized Python 3 Solution

```python
def solution(n: int, wells: list[int], pipes: list[list[int]]) -> int:
    """
    Calculates the minimum total cost to supply water to all n houses.
    
    Models the problem as a Minimum Spanning Tree (MST) using Kruskal's algorithm.
    A virtual node (0) represents the water source, with well costs modeled as edges
    between node 0 and each house i.

    Time Complexity: O((N + M) log(N + M)), where N is the number of houses and M is 
                     the number of pipes. Sorting the combined edge list dominates.
    Space Complexity: O(N + M) to store the edge list and Union-Find parent array.
    """
    # Step 1: Combine well building costs (virtual edges from 0) and existing pipes
    edges = [(cost, 0, i + 1) for i, cost in enumerate(wells)]
    for u, v, cost in pipes:
        edges.append((cost, u, v))

    # Step 2: Sort all edges by cost in ascending order
    edges.sort()

    # Step 3: Kruskal's Algorithm using Union-Find (DSU) with Path Compression
    parent = list(range(n + 1))

    def find(i: int) -> int:
        if parent[i] != i:
            parent[i] = find(parent[i])  # Path compression
        return parent[i]

    total_cost = 0
    edges_count = 0

    for cost, u, v in edges:
        root_u = find(u)
        root_v = find(v)

        if root_u != root_v:
            parent[root_u] = root_v
            total_cost += cost
            edges_count += 1
            # An MST on (N + 1) vertices requires exactly N edges
            if edges_count == n:
                break

    return total_cost
```

---

### Key Improvements Made

1. **Execution Speed:** Replacing `heapq` push/pop loops with `edges.sort()` offloads edge ordering to C-level Timsort, reducing runtime overhead.
2. **Path Compression in DSU:** The `find` function uses path compression to achieve near-constant $O(\alpha(N))$ amortized time per union/find query.
3. **Strict Bounds:** Early loop exit (`edges_count == n`) ensures no redundant edges are evaluated after the minimum spanning tree is fully formed.
"""
Solution for: redundant_connection_ii
"""

### Code QA Audit & Technical Analysis

#### Problem Analysis
The problem requires finding an edge in a directed graph whose removal leaves a valid rooted tree of `n` nodes. Adding an edge to a rooted tree can result in two structural anomalies:
1. **Dual Parents (In-degree = 2):** A node receives two incoming edges.
2. **Cycle:** A directed cycle is formed.

There are three scenarios to consider:
1. **Dual Parents without Cycle:** Node `v` has two incoming edges (`cand1` and `cand2`). Neither is part of a cycle. Removing `cand2` (the edge appearing later) fixes the graph.
2. **Dual Parents with Cycle:** Node `v` has two incoming edges, and one of them forms a cycle. If we temporarily ignore `cand2` and still detect a cycle, `cand1` must be the edge inside the cycle. Otherwise, `cand2` is the culprit.
3. **Cycle without Dual Parents:** All nodes have in-degree $\le 1$, but a cycle exists (the added edge points to the root). The edge that closes the cycle (the last edge processed in the cycle) is the redundant edge.

---

### Python 3 Solution

```python
def solution(edges: list[list[int]]) -> list[int]:
    """
    Finds and returns an edge that can be removed to restore a rooted tree.

    Time Complexity: O(N * α(N)), where N is the number of edges and α is the 
                     Inverse Ackermann function (effectively O(N)).
    Space Complexity: O(N) for parent tracking arrays and DSU structures.
    """
    n = len(edges)
    parent = list(range(n + 1))

    def find(i: int) -> int:
        if parent[i] != i:
            parent[i] = find(parent[i])
        return parent[i]

    # Step 1: Detect if any node has two parents (in-degree == 2)
    parents_map = [0] * (n + 1)
    cand1 = None
    cand2 = None

    for u, v in edges:
        if parents_map[v] == 0:
            parents_map[v] = u
        else:
            cand1 = [parents_map[v], v]
            cand2 = [u, v]
            break

    # Step 2: Use Union-Find to detect cycle (ignoring cand2 if present)
    for u, v in edges:
        if cand2 and u == cand2[0] and v == cand2[1]:
            continue

        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            # Cycle detected
            # If a dual parent exists, cand1 is the edge causing the cycle.
            # Otherwise, current edge [u, v] is the cycle-closing edge.
            return cand1 if cand1 else [u, v]

        parent[root_v] = root_u

    # If no cycle was detected while ignoring cand2, cand2 is the redundant edge
    return cand2
```

---

### Optimizations & Clean Code Improvements Made
1. **Early Termination on Dual-Parent Detection:** Since at most one node can have an in-degree of 2 after adding a single edge, the loop breaks as soon as `cand1` and `cand2` are identified.
2. **Avoided Unnecessary Allocation:** Replaced `[u, v] == cand2` list comparisons with direct element equality checks `u == cand2[0] and v == cand2[1]` to prevent list allocations inside the loop.
3. **Disjoint Set Union (DSU) Path Compression:** Implemented recursive path compression in `find()`, optimizing amortized lookup/union time to $O(\alpha(N))$.
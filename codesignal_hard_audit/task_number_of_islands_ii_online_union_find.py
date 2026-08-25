"""
Solution for: number_of_islands_ii_online_union_find
"""

### Code Audit Summary & Key Findings

1. **Integer Encoding Optimization**: Converting 2D coordinates `(r, c)` to a 1D index `r * n + c` reduces hashing overhead and object creation cost associated with tuples during standard standard operations.
2. **Boundary Validation**: Adding explicit grid boundary checks prevents potential out-of-bounds index lookup anomalies or exceptions when given invalid positions.
3. **Memory Efficiency**: Using a sparse dictionary representation instead of pre-allocating an $m \times n$ matrix ensures optimal performance when grid dimensions $m$ and $n$ are large ($10^5 \times 10^5$) relative to the number of operations $k$.
4. **Recursion Limit Protection**: Using iterative path compression avoids potential recursion depth limit exceptions for extreme edge cases.

---

### Optimized Python 3 Solution

```python
def solution(m: int, n: int, positions: list[list[int]]) -> list[int]:
    """
    Calculates the number of islands after each land position addition.

    Uses dynamic Disjoint Set Union (DSU) with path compression and union by rank.

    Time Complexity: O(k * alpha(m * n)), where k = len(positions) and alpha is 
                    the Inverse Ackermann function (effectively O(1) per query).
    Space Complexity: O(k) auxiliary space for DSU hash structures and output.

    :param m: Number of rows in the grid.
    :param n: Number of columns in the grid.
    :param positions: List of [row, col] coordinates to add land.
    :return: List of island counts after each operation.
    """
    if not positions or m <= 0 or n <= 0:
        return []

    parent = {}
    rank = {}
    count = 0
    result = []

    def find(x: int) -> int:
        """Finds the root parent with iterative path compression."""
        root = x
        while parent[root] != root:
            root = parent[root]
        curr = x
        while curr != root:
            nxt = parent[curr]
            parent[curr] = root
            curr = nxt
        return root

    def union(x: int, y: int) -> bool:
        """Unites two sets by rank. Returns True if sets were merged."""
        px, py = find(x), find(y)
        if px == py:
            return False
        if rank[px] < rank[py]:
            parent[px] = py
        elif rank[px] > rank[py]:
            parent[py] = px
        else:
            parent[py] = px
            rank[px] += 1
        return True

    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

    for r, c in positions:
        # Ignore out-of-bounds positions
        if not (0 <= r < m and 0 <= c < n):
            result.append(count)
            continue

        idx = r * n + c

        # Ignore duplicate land additions
        if idx in parent:
            result.append(count)
            continue

        parent[idx] = idx
        rank[idx] = 0
        count += 1

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                n_idx = nr * n + nc
                if n_idx in parent:
                    if union(idx, n_idx):
                        count -= 1

        result.append(count)

    return result
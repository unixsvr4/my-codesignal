"""
Solution for: strange_printer_ii
"""

Here is the code audit review and optimized Python 3 solution for **Strange Printer II**.

---

### Audit & Optimization Remarks

1. **Bounding Box Calculation**: The original implementation collected all coordinate pairs for each color into lists before finding `min`/`max`. Computing the bounding box in a single pass over the grid reduces memory allocations and runs faster.
2. **Dependency Graph Construction**: When a cell $(r, c)$ inside color $C_1$'s bounding box contains color $C_2$ ($C_2 \neq C_1$), color $C_2$ is printed *on top of* $C_1$. Therefore, in reverse removal order, $C_2$ must be removed before $C_1$ ($C_2 \to C_1$). Tracking unique edges via sets prevents redundant work.
3. **Dependency Resolution**: Utilizing a simple stack with standard list `.pop()` avoids importing `deque` while maintaining $O(1)$ operations per color node during topological sorting (Kahn's algorithm).

---

### Optimized Python 3 Solution

```python
def solution(targetGrid: list[list[int]]) -> bool:
    """Determines whether the target grid can be printed according to the rules.

    Time Complexity: O(U * m * n), where m x n is the grid size and U is the number
    of unique colors (U <= 60 in standard constraints, effectively O(m * n)).
    Space Complexity: O(U) to store bounding boxes, adjacency sets, and in-degrees.
    """
    m, n = len(targetGrid), len(targetGrid[0])

    # Step 1: Compute bounding box for each unique color in a single pass
    # bounds[color] = [min_row, max_row, min_col, max_col]
    bounds = {}
    for r in range(m):
        for c in range(n):
            color = targetGrid[r][c]
            if color not in bounds:
                bounds[color] = [r, r, c, c]
            else:
                b = bounds[color]
                b[1] = r  # max_row expands monotonically as r increases
                if c < b[2]:
                    b[2] = c
                elif c > b[3]:
                    b[3] = c

    # Step 2: Build dependency graph (top/covering color -> bottom/covered color)
    graph = {color: set() for color in bounds}
    indegree = {color: 0 for color in bounds}

    for c1, (min_r, max_r, min_c, max_c) in bounds.items():
        for r in range(min_r, max_r + 1):
            for c in range(min_c, max_c + 1):
                c2 = targetGrid[r][c]
                # c2 is printed over c1, so c2 must be removed before c1
                if c2 != c1 and c1 not in graph[c2]:
                    graph[c2].add(c1)
                    indegree[c1] += 1

    # Step 3: Kahn's algorithm for cycle detection (topological sort)
    zero_degree = [color for color, deg in indegree.items() if deg == 0]
    removed_count = 0

    while zero_degree:
        color = zero_degree.pop()
        removed_count += 1
        for neighbor in graph[color]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                zero_degree.append(neighbor)

    return removed_count == len(bounds)
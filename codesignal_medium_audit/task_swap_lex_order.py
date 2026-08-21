"""
Solution for: swap_lex_order
"""

Here is the optimized, production-ready Python 3 solution for the **Swap Lex Order** task.

### Optimized Solution

```python
from collections import defaultdict
from typing import List

def solution(str_: str, pairs: List[List[int]]) -> str:
    """
    Finds the lexicographically largest string achievable by swapping characters
    at given pair indices any number of times.

    Time Complexity:
        O(N log N + P * α(N)), where N is the length of `str_`, P is the number of pairs,
        and α is the Inverse Ackermann function. Path compression in Disjoint Set Union (DSU)
        ensures near-constant lookup, and character sorting per component takes O(N log N) overall.

    Space Complexity:
        O(N) auxiliary space to store DSU parents, component indices, and character lists.
    """
    n = len(str_)
    parent = list(range(n))

    def find(x: int) -> int:
        # Path compression for near-constant amortized find time
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x: int, y: int) -> None:
        root_x, root_y = find(x), find(y)
        if root_x != root_y:
            parent[root_x] = root_y

    # Convert 1-based indices to 0-based and build connected components
    for u, v in pairs:
        union(u - 1, v - 1)

    # Group index components; since 'i' is iterated sequentially,
    # the index lists in 'groups' are automatically sorted in ascending order.
    groups = defaultdict(list)
    for i in range(n):
        groups[find(i)].append(i)

    # Sort characters within each component in descending order and place them back
    res = list(str_)
    for indices in groups.values():
        chars = sorted((res[i] for i in indices), reverse=True)
        for idx, char in zip(indices, chars):
            res[idx] = char

    return "".join(res)
```

### Key Optimizations & Improvements
1. **Eliminated Redundant Sorting**: In the original implementation, `sorted(indices)` was called for each connected component. Since indices are collected in sequential order (`0` to `n - 1`), `indices` is naturally sorted, removing unnecessary sorting overhead.
2. **Path Compression DSU**: Using recursive path compression yields near $O(1)$ amortized cost per union/find operation.
3. **Type Hinting & Clean Architecture**: Standardized type hints (`str`, `List[List[int]]`) and removed unnecessary imports.
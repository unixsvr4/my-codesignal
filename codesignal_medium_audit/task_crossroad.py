"""
Solution for: crossroad
"""

Here is the optimized, clean Python 3 solution for the **Crossroad** task.

### Optimized Code

```python
def solution(directions: list[str] | str) -> int:
    """Calculates the number of colliding car pairs at a crossroad.
    
    Cars on the North-South axis (N, S) are perpendicular to cars on the
    East-West axis (E, W). The total number of colliding pairs is the product
    of the counts of cars on each perpendicular axis.

    Time Complexity: O(n) where n is the number of cars.
    Space Complexity: O(1) auxiliary space.
    """
    ns_count = directions.count('N') + directions.count('S')
    ew_count = directions.count('E') + directions.count('W')
    
    return ns_count * ew_count
```

---

### Key Improvements & Quality Audit

1. **Algebraic Simplification**:
   - The expression `(N * E + N * W + S * E + S * W)` factors into `(N + S) * (E + W)`.
   - By grouping cars by their movement axis—**North-South (N, S)** vs **East-West (E, W)**—we reduce arithmetic operations.

2. **Performance & Memory Efficiency**:
   - Replaced `collections.Counter` with C-optimized `.count()` calls, avoiding dictionary creation overhead and reducing space complexity to strictly $O(1)$.
   - Performs a minimal number of fast C-level passes over the input sequence.
"""
Solution for: maximal_rectangle
"""

Here is an optimized, clean, and production-ready Python 3 solution for the **Maximal Rectangle** task.

### Python 3 Solution

```python
def solution(matrix: list[list[str]]) -> int:
    """Calculates the area of the largest rectangle containing only '1's

    in a binary matrix.

    Time Complexity: O(R * C) where R is the number of rows and C is the number of columns.
                     Each cell is visited a constant number of times during histogram creation
                     and stack processing.
    Space Complexity: O(C) where C is the number of columns.
                      Used for maintaining column heights and the monotonic stack.
    """
    if not matrix or not matrix[0]:
        return 0

    cols = len(matrix[0])
    heights = [0] * cols
    max_area = 0

    for row in matrix:
        # Update running histogram heights for the current row
        for c in range(cols):
            heights[c] = heights[c] + 1 if row[c] == "1" else 0

        # Calculate the largest rectangle area in the current histogram
        stack = []
        for i in range(cols + 1):
            # Virtual boundary at index `cols` with height 0 to flush remaining elements from stack
            current_height = heights[i] if i < cols else 0

            while stack and heights[stack[-1]] >= current_height:
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)

            stack.append(i)

    return max_area
```

---

### Audit Summary
1. **Time Complexity Optimization**: Runs in $\mathcal{O}(R \times C)$ time, where $R$ is the number of rows and $C$ is the number of columns. This is asymptotically optimal since every matrix element must be examined at least once.
2. **Space Complexity Optimization**: Runs in $\mathcal{O}(C)$ auxiliary space, reusing the `heights` array and stack across rows without mutating external data or using unnecessary nested helper function overhead.
3. **Robustness**: Handles empty input matrices cleanly without raising `IndexError`.
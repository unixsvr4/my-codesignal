"""
Solution for: largest_rectangle_in_histogram
"""

Here is the audited and optimized Python 3 solution for the **Largest Rectangle in Histogram** task.

### Key Improvements Made:
1. **Input Immutability**: Removed in-place mutation of the input list (`heights.append(0)` / `heights.pop()`). Mutating input arguments in-place can cause unexpected side effects in caller contexts or fail if a read-only sequence (like a tuple) is passed.
2. **Type Annotations**: Added PEP 484 type hints for improved static code analysis and readability.
3. **Clean Monotonic Stack Logic**: Refactored the stack sentinel approach to use standard standard Pythonic stack checks (`while stack ...`).

---

### Optimized Python 3 Solution

```python
def solution(heights: list[int]) -> int:
    """
    Calculates the area of the largest rectangle that can be formed within a histogram.

    Algorithm:
    Uses a monotonic increasing stack to track indices of histogram bars. When a bar 
    is encountered that is shorter than the bar at the top of the stack, the stack 
    is popped and areas are calculated with the popped bar as the shortest height.

    Time Complexity: O(N)
        - Each bar index is pushed to and popped from the stack at most once, 
          resulting in linear execution time relative to the number of bars N.

    Space Complexity: O(N)
        - The monotonic stack stores at most N + 1 elements in the worst-case scenario 
          (strictly increasing height sequence).
    """
    stack = []
    max_area = 0
    n = len(heights)

    for i in range(n + 1):
        # Treat the virtual element past the end of the array as height 0
        current_height = heights[i] if i < n else 0

        while stack and heights[stack[-1]] >= current_height:
            height = heights[stack.pop()]
            # Width extends from the element after the new stack top to the current index
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area
"""
Solution for: same_diagonal
"""

An optimal Python 3 solution for the `areOnSameDiagonal` task is provided below.

### Solution Code

```python
def solution(x1: int, y1: int, x2: int, y2: int) -> bool:
    """
    Determines whether two points on a 2D plane lie on the same diagonal.

    Two points lie on the same diagonal if and only if the absolute difference
    between their x-coordinates is equal to the absolute difference between
    their y-coordinates (|x1 - x2| == |y1 - y2|).

    Time Complexity: O(1) - Constant time arithmetic operations.
    Space Complexity: O(1) - Constant memory usage.

    :param x1: x-coordinate of the first point.
    :param y1: y-coordinate of the first point.
    :param x2: x-coordinate of the second point.
    :param y2: y-coordinate of the second point.
    :return: True if the points lie on the same diagonal, False otherwise.
    """
    return abs(x1 - x2) == abs(y1 - y2)
```

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(1)$ — The calculation involves basic subtraction and absolute value checks, executing in constant time regardless of input size.
- **Space Complexity:** $\mathcal{O}(1)$ — Memory consumption is constant as no auxiliary data structures are used.
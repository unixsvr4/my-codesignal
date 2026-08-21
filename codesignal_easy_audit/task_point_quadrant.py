"""
Solution for: point_quadrant
"""

```python
def getPointQuadrant(x: int, y: int) -> int:
    """
    Determines the Cartesian quadrant for a given 2D point (x, y).

    Time Complexity: O(1) - Performs constant time conditional checks.
    Space Complexity: O(1) - Uses a constant amount of memory.

    :param x: The x-coordinate of the point.
    :param y: The y-coordinate of the point.
    :return: Quadrant number (1, 2, 3, 4) or 0 if the point lies on an axis.
    """
    if x == 0 or y == 0:
        return 0

    if x > 0:
        return 1 if y > 0 else 4
    else:
        return 2 if y > 0 else 3
```
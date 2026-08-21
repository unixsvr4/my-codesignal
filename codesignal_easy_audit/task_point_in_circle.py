"""
Solution for: point_in_circle
"""

```python
def solution(
    pointX: int, pointY: int, centerX: int, centerY: int, radius: int
) -> bool:
    """Determines if a given point lies inside or on the boundary of a circle.

    Time Complexity: O(1) - Constant number of basic arithmetic operations.
    Space Complexity: O(1) - Uses a constant amount of memory.

    Args:
        pointX: x-coordinate of the point.
        pointY: y-coordinate of the point.
        centerX: x-coordinate of the circle's center.
        centerY: y-coordinate of the circle's center.
        radius: Radius of the circle.

    Returns:
        True if the point is inside or on the boundary of the circle, False
        otherwise.
    """
    dx = pointX - centerX
    dy = pointY - centerY

    # Compare squared distance with squared radius to avoid floating-point inaccuracies
    return (dx * dx + dy * dy) <= (radius * radius)
```
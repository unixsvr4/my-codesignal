"""
Solution for: manhattan_distance
"""

```python
def taxiCabDistance(x1: int, y1: int, x2: int, y2: int) -> int:
    """
    Calculates the Manhattan distance (L1 distance) between two points in a 2D Cartesian coordinate system.

    The Manhattan distance is the sum of the absolute differences of their Cartesian coordinates.
    Formula: |x1 - x2| + |y1 - y2|

    Args:
        x1: The x-coordinate of the first point.
        y1: The y-coordinate of the first point.
        x2: The x-coordinate of the second point.
        y2: The y-coordinate of the second point.

    Returns:
        An integer representing the Manhattan distance between the two points.

    Constraints:
        -1000 <= x1, y1, x2, y2 <= 1000

    Time Complexity: O(1)
        The function performs a fixed number of arithmetic operations (subtractions, absolute values, and an addition),
        which take constant time regardless of the input values' magnitude (within standard integer limits).

    Space Complexity: O(1)
        The function uses a fixed amount of memory for storing a few variables (dx, dy, and the final result),
        independent of the input values.
    """
    # Calculate the absolute difference in x-coordinates
    dx = abs(x1 - x2)

    # Calculate the absolute difference in y-coordinates
    dy = abs(y1 - y2)

    # The Manhattan distance is the sum of these absolute differences
    return dx + dy

```
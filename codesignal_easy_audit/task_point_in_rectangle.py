"""
Solution for: point_in_rectangle
"""

```python
def isPointInRectangle(pointX: int, pointY: int, rectX1: int, rectY1: int, rectX2: int, rectY2: int) -> bool:
    """
    Determines if a given point lies inside or on the boundary of a rectangle.

    The rectangle is defined by two opposite corners (rectX1, rectY1) and (rectX2, rectY2)
    and is guaranteed to be parallel to the coordinate axes.

    Args:
        pointX: The x-coordinate of the point.
        pointY: The y-coordinate of the point.
        rectX1: The x-coordinate of the first rectangle corner.
        rectY1: The y-coordinate of the first rectangle corner.
        rectX2: The x-coordinate of the second rectangle corner.
        rectY2: The y-coordinate of the second rectangle corner.

    Returns:
        True if the point is inside or on the boundary of the rectangle, False otherwise.

    Time Complexity: O(1)
        The function performs a fixed number of comparisons and min/max operations,
        regardless of the input values.

    Space Complexity: O(1)
        The function uses a fixed amount of auxiliary space for a few variables,
        independent of the input values.
    """
    # Determine the minimum and maximum x-coordinates that define the rectangle's horizontal span.
    # The problem states rectX1 and rectX2 are opposite corners, so one could be smaller than the other.
    min_rect_x = min(rectX1, rectX2)
    max_rect_x = max(rectX1, rectX2)

    # Determine the minimum and maximum y-coordinates that define the rectangle's vertical span.
    # Similarly, rectY1 and rectY2 are opposite corners.
    min_rect_y = min(rectY1, rectY2)
    max_rect_y = max(rectY1, rectY2)

    # A point (pointX, pointY) is inside or on the boundary of the rectangle if
    # its x-coordinate is between or equal to the rectangle's min and max x-coordinates,
    # AND its y-coordinate is between or equal to the rectangle's min and max y-coordinates.
    is_x_in_bounds = min_rect_x <= pointX <= max_rect_x
    is_y_in_bounds = min_rect_y <= pointY <= max_rect_y

    return is_x_in_bounds and is_y_in_bounds

```
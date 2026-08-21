"""
Solution for: knight_one_move
"""

```python
def canKnightMove(startX: int, startY: int, targetX: int, targetY: int) -> bool:
    """
    Determines if a knight can move from the start to the target coordinates in a single move.

    A knight's move is characterized by an 'L' shape: two squares in one cardinal direction
    (horizontal or vertical) and then one square in a perpendicular direction.

    Args:
        startX: The starting x-coordinate (column, 1-indexed).
        startY: The starting y-coordinate (row, 1-indexed).
        targetX: The target x-coordinate (column, 1-indexed).
        targetY: The target y-coordinate (row, 1-indexed).

    Returns:
        True if the knight can move from (startX, startY) to (targetX, targetY) in one move,
        False otherwise.

    Time Complexity: O(1)
        The function performs a fixed number of arithmetic operations (subtractions, absolute
        values) and logical comparisons, regardless of the input coordinate values.

    Space Complexity: O(1)
        The function uses a fixed amount of memory to store a few integer variables
        (delta_x, delta_y), independent of the input size.
    """
    # Calculate the absolute differences in the x and y coordinates.
    # A knight's move is symmetrical, so only the absolute differences matter.
    delta_x = abs(targetX - startX)
    delta_y = abs(targetY - startY)

    # A valid knight move always results in one of two specific patterns for
    # the absolute coordinate differences:
    # 1. The knight moves 2 squares along one axis and 1 square along the perpendicular axis.
    #    This corresponds to (delta_x = 2 and delta_y = 1).
    # 2. Or, the knight moves 1 square along one axis and 2 squares along the perpendicular axis.
    #    This corresponds to (delta_x = 1 and delta_y = 2).
    return (delta_x == 2 and delta_y == 1) or \
           (delta_x == 1 and delta_y == 2)

```
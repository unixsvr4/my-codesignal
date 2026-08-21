"""
Solution for: rook_one_move
"""

```python
def canRookMove(startX: int, startY: int, targetX: int, targetY: int) -> bool:
    """
    Determines if a rook can move from a starting position to a target position
    in a single move on a chessboard.

    A rook moves any number of squares horizontally or vertically.

    Args:
        startX: The starting x-coordinate (column, 1-indexed).
        startY: The starting y-coordinate (row, 1-indexed).
        targetX: The target x-coordinate (column, 1-indexed).
        targetY: The target y-coordinate (row, 1-indexed).

    Returns:
        True if the rook can move from (startX, startY) to (targetX, targetY)
        in one move, False otherwise.

    Constraints:
        1 <= startX, startY, targetX, targetY <= 8
        (startX, startY) != (targetX, targetY) (rook must move)

    Time Complexity: O(1)
        The function performs a fixed number of comparisons and a logical OR
        operation, which are all constant-time operations.

    Space Complexity: O(1)
        The function uses a fixed amount of memory for input parameters and
        a boolean return value, regardless of the input values.
    """
    # A rook can move in a single move if either its x-coordinate remains the same
    # (vertical movement) OR its y-coordinate remains the same (horizontal movement).
    # The problem constraints guarantee that the start and target coordinates
    # are not identical, so we don't need to check for a "no move" scenario.
    return startX == targetX or startY == targetY

```
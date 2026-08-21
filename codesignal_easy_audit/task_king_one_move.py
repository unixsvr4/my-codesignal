"""
Solution for: king_one_move
"""

```python
def solution(startX: int, startY: int, targetX: int, targetY: int) -> bool:
    """Determines if a king on a chessboard can move to a target square in a single move.

    A king can move exactly one square horizontally, vertically, or diagonally.
    This means the maximum absolute difference between the starting and target
    coordinates for both axes must equal 1.

    Time Complexity: O(1) - Constant time operations.
    Space Complexity: O(1) - Constant space usage.

    Args:
        startX (int): The 1-indexed column of the starting position.
        startY (int): The 1-indexed row of the starting position.
        targetX (int): The 1-indexed column of the target position.
        targetY (int): The 1-indexed row of the target position.

    Returns:
        bool: True if the king can make the move in one step, False otherwise.
    """
    dx = abs(startX - targetX)
    dy = abs(startY - targetY)

    return max(dx, dy) == 1
```
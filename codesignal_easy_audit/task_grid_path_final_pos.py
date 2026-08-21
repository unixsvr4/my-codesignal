"""
Solution for: grid_path_final_pos
"""

The provided task requires tracking a position on an infinite 2D grid based on a sequence of movement commands. The solution involves initializing the current position with the given `startX` and `startY` coordinates and then iterating through each character in the `moves` string. For each movement command ('U', 'D', 'L', 'R'), the corresponding coordinate (y for Up/Down, x for Left/Right) is updated by 1. Finally, the function returns the accumulated `[finalX, finalY]` coordinates.

This approach is optimal because it processes each movement command exactly once, leading to a linear time complexity relative to the number of moves. The space complexity is constant as only a few variables are needed to store the current coordinates, regardless of the input size.

```python
def finalGridPosition(startX: int, startY: int, moves: str) -> list[int]:
    """
    Determines the final position on an infinite 2D grid after executing a sequence of movement commands.

    Args:
        startX: An integer representing the initial x-coordinate.
        startY: An integer representing the initial y-coordinate.
        moves: A string consisting of characters 'U' (Up), 'D' (Down), 'L' (Left), 'R' (Right).

    Returns:
        A list of two integers [finalX, finalY] representing the final x and y coordinates.

    Constraints:
        -1000 <= startX, startY <= 1000
        1 <= moves.length <= 100
        Each character in moves will be 'U', 'D', 'L', or 'R'.

    Time Complexity: O(N), where N is the length of the `moves` string.
                     The algorithm iterates through the `moves` string once, performing a constant number of operations
                     (character comparison and arithmetic update) for each movement command.

    Space Complexity: O(1).
                      The solution uses a fixed amount of auxiliary space to store the current x and y coordinates,
                      independent of the length of the `moves` string.
    """
    current_x = startX
    current_y = startY

    for move in moves:
        if move == 'U':
            current_y += 1
        elif move == 'D':
            current_y -= 1
        elif move == 'L':
            current_x -= 1
        elif move == 'R':
            current_x += 1
        # No 'else' case is needed as per constraints, 'moves' only contains 'U', 'D', 'L', 'R'.

    return [current_x, current_y]

```
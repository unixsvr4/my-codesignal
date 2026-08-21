"""
Problem: Robot Walk Final Position
Category: Simulation | Difficulty: Easy

A robot starts at position (0, 0) facing north. It receives a string of
commands: 'F' moves it one step forward in its current facing
direction, 'L' turns it 90 degrees left (counter-clockwise), and 'R'
turns it 90 degrees right (clockwise). Simulate all commands in order
and return the robot's final (x, y) position.

Example:
Input: "FFRFF"
Output: (2, 2)
Explanation: two steps north to (0,2), turn right to face east, two steps east to (2,2).
"""


def solve(commands):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(commands):
    # facing index into DIRS: 0=N, 1=E, 2=S, 3=W
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    facing = 0
    x, y = 0, 0

    for cmd in commands:
        if cmd == "F":
            dx, dy = dirs[facing]
            x += dx
            y += dy
        elif cmd == "R":
            facing = (facing + 1) % 4
        elif cmd == "L":
            facing = (facing - 1) % 4

    return (x, y)


if __name__ == "__main__":
    assert _reference("FFRFF") == (2, 2)
    assert _reference("") == (0, 0)
    assert _reference("RRFF") == (0, -2)
    print("All reference checks passed.")

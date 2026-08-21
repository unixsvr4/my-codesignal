"""
Problem: Grid Robot With Obstacles
Category: Simulation | Difficulty: Medium

A robot starts at (0, 0) on an infinite grid, facing north. It receives
a list of commands: 'F' moves forward one step, 'L'/'R' turn 90 degrees
left/right. There is also a set of obstacle coordinates; if a forward
move would land the robot on an obstacle, that single move is skipped
(the robot stays in place, keeps its facing, and processing continues
with the next command). Return the robot's final (x, y) position.

Example:
Input: commands = "FFFRFF", obstacles = {(0, 2)}
Output: (2, 1)
Explanation: first F goes to (0,1); second F is blocked by the obstacle at
(0,2) and skipped; third F is still blocked (robot re-attempts and is
still facing north with an obstacle ahead) and skipped; R turns to face
east; two F's move to (2, 1).
"""


def solve(commands, obstacles):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(commands, obstacles):
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # N, E, S, W
    facing = 0
    x, y = 0, 0

    for cmd in commands:
        if cmd == "F":
            dx, dy = dirs[facing]
            nx, ny = x + dx, y + dy
            if (nx, ny) not in obstacles:
                x, y = nx, ny
        elif cmd == "R":
            facing = (facing + 1) % 4
        elif cmd == "L":
            facing = (facing - 1) % 4

    return (x, y)


if __name__ == "__main__":
    assert _reference("FFFRFF", {(0, 2)}) == (2, 1)
    assert _reference("F", set()) == (0, 1)
    assert _reference("F", {(0, 1)}) == (0, 0)
    print("All reference checks passed.")

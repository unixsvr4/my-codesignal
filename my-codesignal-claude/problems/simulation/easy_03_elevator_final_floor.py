"""
Problem: Elevator Final Floor
Category: Simulation | Difficulty: Easy

An elevator starts on floor 1 of a building with floors numbered 1
through top_floor. It receives a list of integer moves, where each move
is added to the current floor (positive = up, negative = down). If a
move would take the elevator below floor 1 or above top_floor, that
move is ignored (the elevator stays where it is) and simulation
continues with the next move. Return the final floor.

Example:
Input: moves = [3, -1, 10, -2], top_floor = 5
Output: 1
Explanation: 1 -> 4 -> 3 -> (10 ignored, would exceed 5) -> 1
"""


def solve(moves, top_floor):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(moves, top_floor):
    floor = 1
    for move in moves:
        candidate = floor + move
        if 1 <= candidate <= top_floor:
            floor = candidate
    return floor


if __name__ == "__main__":
    assert _reference([3, -1, 10, -2], 5) == 1
    assert _reference([], 10) == 1
    assert _reference([1, 1, 1], 2) == 2
    print("All reference checks passed.")

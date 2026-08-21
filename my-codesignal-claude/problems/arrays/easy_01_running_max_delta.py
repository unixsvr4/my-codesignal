"""
Problem: Running Max Delta
Category: Arrays | Difficulty: Easy

Given a list of daily temperature readings, return a new list where each
position holds the difference between that day's reading and the highest
reading seen so far (including that day itself). The first day's delta is
always 0.

Example:
Input: [70, 75, 72, 80, 78]
Output: [0, 0, 3, 0, 2]
"""


def solve(readings):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(readings):
    result = []
    running_max = float("-inf")
    for value in readings:
        running_max = max(running_max, value)
        result.append(running_max - value)
    return result


if __name__ == "__main__":
    assert _reference([70, 75, 72, 80, 78]) == [0, 0, 3, 0, 2]
    assert _reference([5]) == [0]
    assert _reference([1, 1, 1]) == [0, 0, 0]
    print("All reference checks passed.")

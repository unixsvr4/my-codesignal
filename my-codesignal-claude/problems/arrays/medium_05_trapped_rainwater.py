"""
Problem: Trapped Rainwater
Category: Arrays | Difficulty: Medium

Given a list of non-negative integers representing an elevation map
where each value is the height of a bar of width 1, compute how much
water can be trapped between the bars after it rains.

Example:
Input: [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
Output: 6
"""


def solve(heights):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(heights):
    if not heights:
        return 0

    n = len(heights)
    left_max = [0] * n
    right_max = [0] * n

    running = 0
    for i in range(n):
        running = max(running, heights[i])
        left_max[i] = running

    running = 0
    for i in range(n - 1, -1, -1):
        running = max(running, heights[i])
        right_max[i] = running

    return sum(min(left_max[i], right_max[i]) - heights[i] for i in range(n))


if __name__ == "__main__":
    assert _reference([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert _reference([4, 2, 0, 3, 2, 5]) == 9
    assert _reference([1, 2, 3]) == 0
    print("All reference checks passed.")

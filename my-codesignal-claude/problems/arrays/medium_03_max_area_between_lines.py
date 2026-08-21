"""
Problem: Max Area Between Two Lines
Category: Arrays | Difficulty: Medium

You are given a list of non-negative integers where each value
represents the height of a vertical line drawn at that index. Choose
two lines that, together with the x-axis, form a container, and return
the maximum amount of water the container can hold. The container's
capacity is (distance between the two indices) * (the shorter of the
two heights).

Example:
Input: [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49
"""


def solve(heights):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        area = width * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


if __name__ == "__main__":
    assert _reference([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert _reference([1, 1]) == 1
    assert _reference([4, 3, 2, 1, 4]) == 16
    print("All reference checks passed.")

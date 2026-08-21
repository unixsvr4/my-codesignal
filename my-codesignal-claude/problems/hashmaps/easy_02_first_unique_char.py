"""
Problem: First Unique Character
Category: Hash Maps | Difficulty: Easy

Given a string, return the index of the first character that appears
exactly once in the string. If every character repeats, return -1.

Example:
Input: "swiss"
Output: 1
Explanation: 's' repeats, but 'w' at index 1 only appears once.
"""


def solve(text):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(text):
    from collections import Counter
    counts = Counter(text)
    for i, ch in enumerate(text):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert _reference("swiss") == 1
    assert _reference("aabb") == -1
    assert _reference("z") == 0
    print("All reference checks passed.")

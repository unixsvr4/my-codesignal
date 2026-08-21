"""
Problem: Longest Substring Without Repeats
Category: Hash Maps | Difficulty: Medium

Given a string, find the length of the longest contiguous substring
that does not contain any repeated characters. Use a hash map to track
the last seen index of each character so the sliding window can jump
directly past a repeat instead of shrinking one step at a time.

Example:
Input: "abcabcbb"
Output: 3
Explanation: "abc" is the longest substring without repeating characters.
"""


def solve(text):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(text):
    last_seen = {}
    window_start = 0
    best = 0
    for i, ch in enumerate(text):
        if ch in last_seen and last_seen[ch] >= window_start:
            window_start = last_seen[ch] + 1
        last_seen[ch] = i
        best = max(best, i - window_start + 1)
    return best


if __name__ == "__main__":
    assert _reference("abcabcbb") == 3
    assert _reference("bbbbb") == 1
    assert _reference("") == 0
    print("All reference checks passed.")

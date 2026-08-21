"""
Problem: Anagram Check
Category: Hash Maps | Difficulty: Easy

Given two strings, determine whether the second string is an anagram of
the first (i.e. uses exactly the same characters with the same
frequencies, possibly in a different order). Return True or False.

Example:
Input: s1 = "listen", s2 = "silent"
Output: True
"""


def solve(s1, s2):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(s1, s2):
    from collections import Counter
    return Counter(s1) == Counter(s2)


if __name__ == "__main__":
    assert _reference("listen", "silent") is True
    assert _reference("rat", "car") is False
    assert _reference("aabbcc", "abcabc") is True
    print("All reference checks passed.")

"""
Problem: Top Frequent Word
Category: Hash Maps | Difficulty: Easy

Given a list of lowercase words, return the word that occurs most
often. If there is a tie, return whichever tied word comes first
alphabetically.

Example:
Input: ["dog", "cat", "dog", "bird", "cat", "dog"]
Output: "dog"
"""


def solve(words):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(words):
    from collections import Counter
    counts = Counter(words)
    max_count = max(counts.values())
    candidates = [w for w, c in counts.items() if c == max_count]
    return min(candidates)


if __name__ == "__main__":
    assert _reference(["dog", "cat", "dog", "bird", "cat", "dog"]) == "dog"
    assert _reference(["b", "a"]) == "a"
    assert _reference(["x"]) == "x"
    print("All reference checks passed.")

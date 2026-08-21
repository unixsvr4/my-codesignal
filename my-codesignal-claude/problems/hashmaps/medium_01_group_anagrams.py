"""
Problem: Group Anagrams
Category: Hash Maps | Difficulty: Medium

Given a list of lowercase strings, group the strings that are anagrams
of each other. Return the groups as a list of lists; the order of the
groups and the order of strings within a group do not matter for
grading (this reference returns them in first-seen order).

Example:
Input: ["eat", "tea", "tan", "ate", "nat", "bat"]
Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
"""


def solve(words):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(words):
    from collections import defaultdict
    groups = defaultdict(list)
    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)
    return list(groups.values())


if __name__ == "__main__":
    assert _reference(["eat", "tea", "tan", "ate", "nat", "bat"]) == [
        ["eat", "tea", "ate"], ["tan", "nat"], ["bat"]
    ]
    assert _reference([""]) == [[""]]
    assert _reference(["a"]) == [["a"]]
    print("All reference checks passed.")

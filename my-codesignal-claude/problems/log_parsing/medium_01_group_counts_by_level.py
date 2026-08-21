"""
Problem: Group Counts By Level
Category: Log Parsing | Difficulty: Medium

Given a list of log lines "<timestamp> <LEVEL> <message>", return a
dict mapping each LEVEL that appears to the number of lines with that
level. Levels should appear in the dict in the order they were first
seen.

Example:
Input: ["1 INFO a", "2 ERROR b", "3 INFO c", "4 WARN d", "5 ERROR e"]
Output: {"INFO": 2, "ERROR": 2, "WARN": 1}
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    from collections import Counter
    levels = [line.split(" ", 2)[1] for line in lines]
    return dict(Counter(levels))


if __name__ == "__main__":
    assert _reference(["1 INFO a", "2 ERROR b", "3 INFO c", "4 WARN d", "5 ERROR e"]) == {
        "INFO": 2, "ERROR": 2, "WARN": 1
    }
    assert _reference([]) == {}
    assert _reference(["1 WARN x"]) == {"WARN": 1}
    print("All reference checks passed.")

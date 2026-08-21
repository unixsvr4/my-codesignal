"""
Problem: Extract Log Levels
Category: Log Parsing | Difficulty: Easy

Each line in a list of log lines has the format
"<timestamp> <LEVEL> <message>", where LEVEL is one of INFO, WARN, or
ERROR, and the timestamp itself never contains spaces. Return a list of
just the LEVEL tokens, in the same order as the input lines.

Example:
Input: ["10:01:00 INFO boot ok", "10:01:05 ERROR disk full"]
Output: ["INFO", "ERROR"]
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    return [line.split(" ", 2)[1] for line in lines]


if __name__ == "__main__":
    assert _reference(["10:01:00 INFO boot ok", "10:01:05 ERROR disk full"]) == ["INFO", "ERROR"]
    assert _reference(["00:00:01 WARN low memory"]) == ["WARN"]
    assert _reference([]) == []
    print("All reference checks passed.")

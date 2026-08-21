"""
Problem: Filter Malformed Lines
Category: Log Parsing | Difficulty: Easy

A well-formed log line has exactly 3 whitespace-separated fields, where
the first field looks like a timestamp (contains a colon, e.g.
"10:00") and the second field is one of INFO, WARN, or ERROR. Given a
list of raw lines, return only the well-formed ones, preserving order.

Example:
Input: ["10:00 INFO ready", "bad line here", "10:01 WARN slow"]
Output: ["10:00 INFO ready", "10:01 WARN slow"]
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
_VALID_LEVELS = {"INFO", "WARN", "ERROR"}


def _reference(lines):
    result = []
    for line in lines:
        fields = line.split()
        if len(fields) == 3 and ":" in fields[0] and fields[1] in _VALID_LEVELS:
            result.append(line)
    return result


if __name__ == "__main__":
    assert _reference(["10:00 INFO ready", "bad line here", "10:01 WARN slow"]) == [
        "10:00 INFO ready", "10:01 WARN slow"
    ]
    assert _reference([]) == []
    assert _reference(["a b c d", "10:00 NOTALEVEL x"]) == []
    print("All reference checks passed.")

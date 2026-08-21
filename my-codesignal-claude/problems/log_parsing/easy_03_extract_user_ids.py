"""
Problem: Extract User IDs
Category: Log Parsing | Difficulty: Easy

Each log line contains a "user=<id>" token somewhere among
space-separated fields, where <id> is a run of digits. Return a list of
the extracted ids as integers, in the order the lines appear. Assume
every line contains exactly one such token.

Example:
Input: ["ts=1 user=42 action=login", "ts=2 user=7 action=logout"]
Output: [42, 7]
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    result = []
    for line in lines:
        for field in line.split():
            if field.startswith("user="):
                result.append(int(field[len("user="):]))
                break
    return result


if __name__ == "__main__":
    assert _reference(["ts=1 user=42 action=login", "ts=2 user=7 action=logout"]) == [42, 7]
    assert _reference(["user=1"]) == [1]
    assert _reference([]) == []
    print("All reference checks passed.")

"""
Problem: Top N Error Sources
Category: Log Parsing | Difficulty: Medium

Given a list of log lines in the format
"<timestamp> ERROR service=<name> ..." (only ERROR lines matter; other
levels should be ignored, and non-ERROR lines might not even have a
service field), return the N service names with the most ERROR lines,
ordered by count descending, then alphabetically for ties.

Example:
Input: lines = [
    "1 ERROR service=auth msg=timeout",
    "2 ERROR service=billing msg=timeout",
    "3 ERROR service=auth msg=retry",
    "4 INFO service=auth msg=ok",
    "5 ERROR service=billing msg=retry",
    "6 ERROR service=cache msg=miss",
], n = 2
Output: ["auth", "billing"]
"""


def solve(lines, n):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines, n):
    from collections import Counter
    counts = Counter()
    for line in lines:
        fields = line.split()
        if fields[1] != "ERROR":
            continue
        for field in fields[2:]:
            if field.startswith("service="):
                counts[field.split("=")[1]] += 1
                break

    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [name for name, _ in ranked[:n]]


if __name__ == "__main__":
    sample = [
        "1 ERROR service=auth msg=timeout",
        "2 ERROR service=billing msg=timeout",
        "3 ERROR service=auth msg=retry",
        "4 INFO service=auth msg=ok",
        "5 ERROR service=billing msg=retry",
        "6 ERROR service=cache msg=miss",
    ]
    assert _reference(sample, 2) == ["auth", "billing"]
    assert _reference(sample, 1) == ["auth"]
    assert _reference([], 3) == []
    print("All reference checks passed.")

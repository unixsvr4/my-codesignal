"""
Problem: Count Error Lines
Category: Log Parsing | Difficulty: Easy

Given a list of log lines in the format "<timestamp> <LEVEL> <message>",
return how many of the lines have LEVEL equal to "ERROR".

Example:
Input: ["1 INFO ok", "2 ERROR fail", "3 ERROR fail", "4 WARN slow"]
Output: 2
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    return sum(1 for line in lines if line.split(" ", 2)[1] == "ERROR")


if __name__ == "__main__":
    assert _reference(["1 INFO ok", "2 ERROR fail", "3 ERROR fail", "4 WARN slow"]) == 2
    assert _reference([]) == 0
    assert _reference(["1 ERROR x"]) == 1
    print("All reference checks passed.")

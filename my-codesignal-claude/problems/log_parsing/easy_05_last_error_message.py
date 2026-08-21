"""
Problem: Last Error Message
Category: Log Parsing | Difficulty: Easy

Given a list of log lines in the format "<timestamp> <LEVEL> <message>"
(the message may itself contain spaces, so it is everything after the
second field), return the message text of the last line whose LEVEL is
"ERROR". If there is no ERROR line, return None.

Example:
Input: ["1 INFO ok", "2 ERROR disk full", "3 ERROR out of memory"]
Output: "out of memory"
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    last_message = None
    for line in lines:
        timestamp, level, message = line.split(" ", 2)
        if level == "ERROR":
            last_message = message
    return last_message


if __name__ == "__main__":
    assert _reference(["1 INFO ok", "2 ERROR disk full", "3 ERROR out of memory"]) == "out of memory"
    assert _reference(["1 INFO ok"]) is None
    assert _reference([]) is None
    print("All reference checks passed.")

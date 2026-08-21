"""
Problem: Error Burst Detection
Category: Log Parsing | Difficulty: Medium

You are given a list of log lines "<second> <LEVEL> <message>", where
<second> is an integer number of seconds since start (strictly
increasing across lines), and a window size w. Return True if there
exists any window of w consecutive seconds (inclusive range
[t, t + w - 1]) containing 3 or more ERROR lines, otherwise False.

Example:
Input: lines = ["1 ERROR a", "2 ERROR b", "3 ERROR c"], w = 3
Output: True
Explanation: seconds 1, 2, and 3 fit inside the 3-second window [1, 3] and are all ERROR lines.
"""


def solve(lines, w):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines, w):
    error_times = [int(line.split(" ", 2)[0]) for line in lines if line.split(" ", 2)[1] == "ERROR"]
    error_times.sort()

    left = 0
    for right in range(len(error_times)):
        while error_times[right] - error_times[left] >= w:
            left += 1
        if right - left + 1 >= 3:
            return True
    return False


if __name__ == "__main__":
    assert _reference(["1 ERROR a", "2 ERROR b", "3 ERROR c"], 3) is True
    assert _reference(["1 ERROR a", "10 ERROR b", "20 ERROR c"], 3) is False
    assert _reference(["1 INFO a", "2 INFO b"], 5) is False
    print("All reference checks passed.")

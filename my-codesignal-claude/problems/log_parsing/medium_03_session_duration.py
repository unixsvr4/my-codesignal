"""
Problem: Session Duration Per User
Category: Log Parsing | Difficulty: Medium

Given a list of log lines in the format
"<second> user=<id> action=<login|logout>" (seconds increasing overall,
but not necessarily grouped by user), compute the total number of
seconds each user was logged in. Assume login/logout events for a given
user always alternate correctly starting with login, and every login
has a matching later logout. Return a dict mapping user id (int) to
total seconds logged in.

Example:
Input: [
    "0 user=1 action=login",
    "5 user=2 action=login",
    "10 user=1 action=logout",
    "20 user=2 action=logout",
]
Output: {1: 10, 2: 15}
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    login_times = {}
    totals = {}
    for line in lines:
        second_str, user_field, action_field = line.split()
        second = int(second_str)
        user_id = int(user_field.split("=")[1])
        action = action_field.split("=")[1]

        if action == "login":
            login_times[user_id] = second
        else:  # logout
            start = login_times.pop(user_id)
            totals[user_id] = totals.get(user_id, 0) + (second - start)

    return totals


if __name__ == "__main__":
    sample = [
        "0 user=1 action=login",
        "5 user=2 action=login",
        "10 user=1 action=logout",
        "20 user=2 action=logout",
    ]
    assert _reference(sample) == {1: 10, 2: 15}
    assert _reference(["0 user=9 action=login", "3 user=9 action=logout"]) == {9: 3}
    assert _reference([]) == {}
    print("All reference checks passed.")

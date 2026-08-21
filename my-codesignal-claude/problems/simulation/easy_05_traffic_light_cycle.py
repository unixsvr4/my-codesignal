"""
Problem: Traffic Light State After N Seconds
Category: Simulation | Difficulty: Easy

A traffic light cycles through states in order: "GREEN" for 5 seconds,
then "YELLOW" for 2 seconds, then "RED" for 4 seconds, then back to
"GREEN". It starts in the "GREEN" state at second 0. Given a
non-negative integer seconds_elapsed, return the light's state at that
moment.

Example:
Input: 6
Output: "YELLOW"
Explanation: seconds 0-4 are GREEN, 5-6 are YELLOW, so second 6 is YELLOW.
"""


def solve(seconds_elapsed):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(seconds_elapsed):
    cycle = [("GREEN", 5), ("YELLOW", 2), ("RED", 4)]
    cycle_length = sum(duration for _, duration in cycle)
    position = seconds_elapsed % cycle_length

    for state, duration in cycle:
        if position < duration:
            return state
        position -= duration

    return cycle[-1][0]  # unreachable in practice, kept for safety


if __name__ == "__main__":
    assert _reference(6) == "YELLOW"
    assert _reference(0) == "GREEN"
    assert _reference(11) == "GREEN"
    print("All reference checks passed.")

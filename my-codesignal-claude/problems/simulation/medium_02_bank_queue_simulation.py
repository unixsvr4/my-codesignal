"""
Problem: Bank Queue Wait Times
Category: Simulation | Difficulty: Medium

A bank has a single teller. Customers arrive with given arrival times
and service durations (both in minutes), given as a list of
(arrival_time, service_duration) pairs already sorted by arrival_time.
The teller serves one customer at a time, in arrival order, and cannot
start a customer's service before that customer has arrived. Return a
list of each customer's total wait time (the time between their arrival
and when their service begins), in the same order as the input.

Example:
Input: [(0, 5), (1, 3), (10, 2)]
Output: [0, 4, 0]
Explanation: customer 0 is served immediately (0 wait). Customer 1
arrives at 1 but the teller is busy until 5, so waits 4 minutes.
Customer 2 arrives at 10, well after the teller freed up at 8, so waits 0.
"""


def solve(customers):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(customers):
    waits = []
    teller_free_at = 0

    for arrival, duration in customers:
        start_time = max(arrival, teller_free_at)
        waits.append(start_time - arrival)
        teller_free_at = start_time + duration

    return waits


if __name__ == "__main__":
    assert _reference([(0, 5), (1, 3), (10, 2)]) == [0, 4, 0]
    assert _reference([(0, 1)]) == [0]
    assert _reference([(0, 2), (1, 2), (2, 2)]) == [0, 1, 2]
    print("All reference checks passed.")

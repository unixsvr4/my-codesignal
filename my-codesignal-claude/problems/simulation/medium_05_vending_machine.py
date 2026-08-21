"""
Problem: Vending Machine Change
Category: Simulation | Difficulty: Medium

Simulate a vending machine that only accepts exact coin insertions one
at a time and must dispense change using the fewest coins possible from
a limited stock. You are given the machine's coin stock as a dict
mapping coin denomination (int) to count available (e.g.
{25: 4, 10: 6, 5: 10, 1: 20}), and a required change amount. Using a
greedy largest-denomination-first approach (respecting stock limits),
return a dict of denomination -> count used to make the change, or None
if it is impossible to make exact change with the available stock.

Example:
Input: stock = {25: 4, 10: 6, 5: 10, 1: 20}, amount = 41
Output: {25: 1, 10: 1, 5: 1, 1: 1}
"""


def solve(stock, amount):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(stock, amount):
    remaining = amount
    used = {}

    for denom in sorted(stock.keys(), reverse=True):
        available = stock[denom]
        take = min(available, remaining // denom)
        if take > 0:
            used[denom] = take
            remaining -= take * denom

    if remaining != 0:
        return None

    return used


if __name__ == "__main__":
    assert _reference({25: 4, 10: 6, 5: 10, 1: 20}, 41) == {25: 1, 10: 1, 5: 1, 1: 1}
    assert _reference({25: 0, 10: 0, 5: 0, 1: 3}, 5) is None
    assert _reference({10: 1}, 10) == {10: 1}
    print("All reference checks passed.")

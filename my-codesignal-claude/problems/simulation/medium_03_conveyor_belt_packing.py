"""
Problem: Conveyor Belt Bin Packing
Category: Simulation | Difficulty: Medium

Boxes of given weights arrive one at a time on a conveyor belt and must
be placed into bins, each with the same weight capacity. A box is
placed into the first currently-open bin (in the order bins were
opened) that has enough remaining capacity; if no open bin has enough
room, a new bin is opened for it. Return the number of bins used after
all boxes have been placed.

Example:
Input: weights = [6, 6, 6], capacity = 10
Output: 3
Explanation: bin1 takes the first 6 (4 capacity left, too little for the
next 6), so each remaining box opens its own new bin.
"""


def solve(weights, capacity):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(weights, capacity):
    bins_remaining = []  # remaining capacity of each open bin, in open order

    for weight in weights:
        placed = False
        for i in range(len(bins_remaining)):
            if bins_remaining[i] >= weight:
                bins_remaining[i] -= weight
                placed = True
                break
        if not placed:
            bins_remaining.append(capacity - weight)

    return len(bins_remaining)


if __name__ == "__main__":
    assert _reference([4, 3, 2], 10) == 1
    assert _reference([6, 6, 6], 10) == 3
    assert _reference([5, 5, 5, 5], 10) == 2
    print("All reference checks passed.")

"""
Problem: Longest Consecutive Run
Category: Hash Maps | Difficulty: Medium

Given an unsorted list of integers, find the length of the longest run
of consecutive integers (e.g. 3, 4, 5, 6) that can be formed using
values from the list. The algorithm must run in O(n) time, so sorting
the whole list is not allowed as your primary approach.

Example:
Input: [100, 4, 200, 1, 3, 2]
Output: 4
Explanation: the run 1, 2, 3, 4 has length 4.
"""


def solve(nums):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums):
    num_set = set(nums)
    best = 0
    for x in num_set:
        if x - 1 not in num_set:  # only start counting from the beginning of a run
            length = 1
            current = x
            while current + 1 in num_set:
                current += 1
                length += 1
            best = max(best, length)
    return best


if __name__ == "__main__":
    assert _reference([100, 4, 200, 1, 3, 2]) == 4
    assert _reference([]) == 0
    assert _reference([1, 2, 0, 1]) == 3
    print("All reference checks passed.")

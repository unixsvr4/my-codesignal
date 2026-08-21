"""
Problem: Minimum Length Subarray At Least Target
Category: Arrays | Difficulty: Medium

Given a list of positive integers and a target sum, find the length of
the shortest contiguous subarray whose sum is greater than or equal to
the target. If no such subarray exists, return 0.

Example:
Input: nums = [2, 3, 1, 2, 4, 3], target = 7
Output: 2
Explanation: [4, 3] has sum 7 and length 2, the shortest possible.
"""


def solve(nums, target):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(nums, target):
    left = 0
    current_sum = 0
    best_len = float("inf")

    for right in range(len(nums)):
        current_sum += nums[right]
        while current_sum >= target:
            best_len = min(best_len, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return best_len if best_len != float("inf") else 0


if __name__ == "__main__":
    assert _reference([2, 3, 1, 2, 4, 3], 7) == 2
    assert _reference([1, 1, 1, 1], 100) == 0
    assert _reference([5], 5) == 1
    print("All reference checks passed.")

"""
Solution for: longest_increasing_subsequence_o_n_log_n
"""

Here is the audit review and production-ready Python 3 implementation for the **Longest Increasing Subsequence ($O(n \log n)$)** task.

### Code Review Summary
* **Correctness:** The algorithm correctly uses patience sorting / binary search to find the longest strictly increasing subsequence. `bisect_left` properly enforces the *strictly increasing* condition by replacing equal values rather than appending them.
* **Edge Cases:** Correctly handles empty arrays (returns `0`), arrays with duplicates, and strictly decreasing arrays.
* **Complexity:** Complies with the optimal $O(n \log n)$ time complexity and $O(n)$ space complexity standard.

---

### Optimized Python 3 Solution

```python
import bisect


def solution(nums: list[int]) -> int:
    """Calculates the length of the longest strictly increasing subsequence.

    Time Complexity: O(N log N), where N is the length of `nums`.
        We iterate through `nums` once (O(N)), and for each element perform
        a binary search on `tails` (O(log N)).
    Space Complexity: O(N) in the worst case, to store the `tails` array.

    :param nums: A list of integers.
    :return: The maximum length of a strictly increasing subsequence.
    """
    tails: list[int] = []

    for num in nums:
        idx = bisect.bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num

    return len(tails)
"""
Solution for: sliding_window_maximum
"""

### Quality Assurance Task Audit Report

**Task Name:** Sliding Window Maximum  
**Task ID:** 14  
**Audit Status:** Approved with Quality Improvements (Docstring, Type Hints, Edge-Case Handling)

---

### Audit Findings & Recommendations

1. **Algorithm Efficiency:** The monotonic deque approach is optimal, operating in $\mathcal{O}(N)$ time complexity and $\mathcal{O}(K)$ auxiliary space.
2. **Edge Cases:** Guard clauses should handle empty input arrays (`nums`) or invalid window sizes (`k <= 0`).
3. **Clean Code & Type Hints:** Python 3 typing (`list[int]`) and comprehensive docstrings detailing algorithmic complexities are added to align with enterprise code standards.
4. **Monotonic Deque Optimization:** Changing `nums[dq[-1]] < num` to `nums[dq[-1]] <= num` prevents redundant equal elements from staying in the queue, slightly reducing queue footprint for arrays with duplicates.

---

### Production-Grade Python 3 Solution

```python
from collections import deque

def solution(nums: list[int], k: int) -> list[int]:
    """
    Computes the maximum value in every sliding window of size `k` moving across an array.

    Utilizes a double-ended queue (deque) maintaining indices of elements in a 
    monotonically decreasing order based on their values.

    :param nums: List of integers representing the input array.
    :param k: Positional integer representing the sliding window size.
    :return: List of integers containing the maximum value for each window position.

    Time Complexity:
        O(N) - Each index is pushed and popped from the deque at most once, 
        where N is the length of `nums`.

    Space Complexity:
        O(K) - Auxiliary space required for the deque storing at most `k` indices 
        (excluding the O(N - K + 1) memory allocated for the output list).
    """
    if not nums or k <= 0:
        return []
    
    dq: deque[int] = deque()  # Monotonic queue storing indices
    result: list[int] = []

    for i, num in enumerate(nums):
        # 1. Remove indices that fall outside the left boundary of the current window
        if dq and dq[0] <= i - k:
            dq.popleft()

        # 2. Maintain monotonic decreasing property by popping smaller/equal elements
        while dq and nums[dq[-1]] <= num:
            dq.pop()

        # 3. Append current element index
        dq.append(i)

        # 4. Append the max element (at the front of deque) once window reaches size k
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
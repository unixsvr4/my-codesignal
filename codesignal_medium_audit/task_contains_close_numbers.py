"""
Solution for: contains_close_numbers
"""

Here is the optimized and audited Python 3 solution for the **Contains Close Numbers** task:

```python
def solution(nums: list[int], k: int) -> bool:
    """
    Checks if there are two distinct indices i and j in nums such that
    nums[i] == nums[j] and |i - j| <= k.

    Time Complexity: O(N)
        A single linear pass through the list `nums` of length N.
        Hash map lookups and insertions take O(1) average time.

    Space Complexity: O(min(N, U))
        Stores at most U unique elements in the dictionary, where U is the
        number of unique elements in `nums`, bounded by N.
    """
    last_seen = {}

    for i, num in enumerate(nums):
        if num in last_seen and i - last_seen[num] <= k:
            return True
        last_seen[num] = i

    return False
```

### Audit & Optimization Summary
1. **Correctness**: Storing and continually updating `last_seen[num]` with the most recent index `i` guarantees that any subsequent duplicate will be compared against the closest previous occurrence, maximizing the chance of satisfying `i - last_seen[num] <= k`.
2. **Edge Cases**:
   - `k <= 0`: Naturally returns `False` as `i - last_seen[num] >= 1` for distinct indices.
   - Empty or single-element `nums`: Returns `False` as the loop completes without finding a duplicate pair.
3. **Efficiency**: Avoids unnecessary memory cleanup overhead (e.g., maintaining a sliding window set with `remove` operations) while maintaining optimal $O(N)$ time and $O(N)$ space bounds using built-in high-performance dictionary operations.
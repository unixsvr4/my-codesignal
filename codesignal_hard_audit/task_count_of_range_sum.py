"""
Solution for: count_of_range_sum
"""

Here is the optimized, clean Python 3 solution using a **Divide and Conquer (Merge Sort)** approach. This method eliminates external dependencies like `sortedcontainers` while achieving an optimal $O(N \log N)$ time complexity.

### Python 3 Solution

```python
def solution(nums: list[int], lower: int, upper: int) -> int:
    """Calculates the number of range sums in nums that lie within [lower, upper] inclusive.

    Time Complexity: O(N log N), where N is the length of `nums`.
    Space Complexity: O(N), for storing the prefix sums and recursion stack.
    """
    prefix = [0]
    for num in nums:
        prefix.append(prefix[-1] + num)

    def count_and_sort(left: int, right: int) -> int:
        if right - left <= 1:
            return 0

        mid = (left + right) // 2
        count = count_and_sort(left, mid) + count_and_sort(mid, right)

        # Two-pointer check to count valid range sums crossing the mid boundary
        i = j = mid
        for k in range(left, mid):
            while i < right and prefix[i] - prefix[k] < lower:
                i += 1
            while j < right and prefix[j] - prefix[k] <= upper:
                j += 1
            count += j - i

        # In-place merge of two sorted sub-arrays (Timsort runs in O(M) time on sorted runs)
        prefix[left:right] = sorted(prefix[left:right])
        return count

    return count_and_sort(0, len(prefix))
```

### Complexity
- **Time Complexity:** $\mathcal{O}(N \log N)$, where $N$ is the number of elements in `nums`. The prefix sum array of size $N+1$ is recursively divided in half. At each step, counting across the split takes linear time $\mathcal{O}(M)$ using two pointers, and CPython's built-in `sorted()` detects the pre-sorted sub-runs to merge in linear time $\mathcal{O}(M)$.
- **Space Complexity:** $\mathcal{O}(N)$, required for storing the prefix sums and recursion call stack of depth $\mathcal{O}(\log N)$.
"""
Solution for: maximum_sum_of_3_non_overlapping_subarrays
"""

Here is the optimized, clean Python 3 solution for the **Maximum Sum of 3 Non-Overlapping Subarrays** task.

### Python 3 Solution

```python
def solution(nums: list[int], k: int) -> list[int]:
    """
    Finds three non-overlapping subarrays of length k with the maximum combined sum.
    If multiple solutions exist, returns the lexicographically smallest starting indices.

    Time Complexity: O(n) where n is the length of `nums`.
    Space Complexity: O(n) for storing window sums and index trackers.
    """
    n = len(nums)
    
    # Calculate sum of all subarrays of length k
    window_sum = sum(nums[:k])
    sums = [window_sum]
    for i in range(n - k):
        window_sum += nums[i + k] - nums[i]
        sums.append(window_sum)

    num_windows = len(sums)

    # left[i] stores the index of the max window sum in range [0, i]
    left = [0] * num_windows
    best_left = 0
    for i in range(num_windows):
        if sums[i] > sums[best_left]:
            best_left = i
        left[i] = best_left

    # right[i] stores the index of the max window sum in range [i, num_windows - 1]
    right = [0] * num_windows
    best_right = num_windows - 1
    for i in range(num_windows - 1, -1, -1):
        if sums[i] >= sums[best_right]:
            best_right = i
        right[i] = best_right

    # Iterate over possible middle subarray starting positions j
    max_total = -1
    ans = []
    for j in range(k, num_windows - k):
        i = left[j - k]
        l = right[j + k]
        total = sums[i] + sums[j] + sums[l]
        
        # Strict inequality preserves lexicographically smallest tuple (i, j, l)
        if total > max_total:
            max_total = total
            ans = [i, j, l]

    return ans
```

### Key Highlights & Verification

1. **Sliding Window Precomputation**: Calculating window sums of length `k` takes $O(n)$ time using a sliding window technique.
2. **Left/Right Best Index Arrays**: 
   - `left[i]` captures the earliest starting index of the maximum window sum up to `i` (`>` comparison ensures smaller indices are retained).
   - `right[i]` captures the earliest starting index of the maximum window sum from `i` to the end (`>=` comparison while iterating backward ensures smaller indices update `best_right`).
3. **Lexicographical Tie-breaking**: By strictly updating `max_total` (`total > max_total`) while sweeping $j$ from left to right, we guarantee the lexicographically smallest triplet $[i, j, l]$ is returned.
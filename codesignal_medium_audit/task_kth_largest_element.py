"""
Solution for: kth_largest_element
"""

### Code Quality & QA Audit Report

#### Current Implementation Analysis
```python
import heapq

def solution(nums, k):
    return heapq.nlargest(k, nums)[-1]
```

* **Correctness:** Correctly solves the problem for valid inputs ($1 \le k \le \text{len}(nums)$).
* **Time Complexity:** $\mathcal{O}(N \log k)$ — `heapq.nlargest` uses a min-heap of size $k$ under the hood in C.
* **Space Complexity:** $\mathcal{O}(k)$ — Requires auxiliary space to store the top $k$ elements.
* **Audit Assessment:** While `heapq.nlargest` is concise and uses C-level optimizations, an optimal algorithmic solution achieves **$\mathcal{O}(N)$ average time complexity** using the **Quickselect algorithm** (Hoare's selection algorithm) with $\mathcal{O}(1)$ auxiliary space.

---

### Optimized Python 3 Solution

The optimal standard approach uses an iterative **Randomized Quickselect** algorithm. It reduces average time complexity from $\mathcal{O}(N \log k)$ to $\mathcal{O}(N)$ while maintaining $\mathcal{O}(1)$ auxiliary space complexity.

```python
import random


def solution(nums: list[int], k: int) -> int:
    """
    Finds the k-th largest element in an unsorted array using Randomized Quickselect.

    Time Complexity:
        - Average Case: O(N), where N is the length of `nums`.
        - Worst Case: O(N^2), statistically rare due to random pivot selection.

    Space Complexity:
        - Auxiliary Space: O(1) auxiliary space (iterative implementation).
        - Memory Note: Modifies input array in-place. A local shallow copy list(nums)
          can be created if input mutation is prohibited.
    """
    # Converting 1-based k-th largest to 0-based target index in sorted order
    target_idx = len(nums) - k
    left, right = 0, len(nums) - 1

    while left <= right:
        # Choose a random pivot index to guarantee O(N) average performance
        pivot_idx = random.randint(left, right)
        pivot_val = nums[pivot_idx]

        # Lomuto partition scheme: move pivot to the end
        nums[pivot_idx], nums[right] = nums[right], nums[pivot_idx]

        store_idx = left
        for i in range(left, right):
            if nums[i] < pivot_val:
                nums[i], nums[store_idx] = nums[store_idx], nums[i]
                store_idx += 1

        # Place pivot in its final sorted position
        nums[store_idx], nums[right] = nums[right], nums[store_idx]

        # Narrow search bounds based on pivot location
        if store_idx == target_idx:
            return nums[store_idx]
        elif store_idx < target_idx:
            left = store_idx + 1
        else:
            right = store_idx - 1

    return -1  # Fallback for empty or invalid inputs
```
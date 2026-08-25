"""
Solution for: sliding_window_median
"""

### Code Review & Audit Assessment

#### **Current Implementation Evaluation**
1. **External Dependency Risk:** The reference implementation relies on `sortedcontainers.SortedList`. Third-party dependencies are often unavailable or restricted in automated candidate evaluation environments (such as standard CodeSignal test runners).
2. **Performance Considerations:** While `SortedList` provides logarithmic insertion and removal, standard library heap-based lazy deletion yields equivalent $O(N \log k)$ runtime complexity using built-in modules (`heapq`, `collections.defaultdict`), reducing execution overhead and external package dependencies.

---

### Optimized Production Solution

The optimal standard-library approach uses a **Two-Heap (Max-Heap + Min-Heap) pattern with Lazy Deletion**:
- **`max_heap`** (stores negated values): Holds the smaller half of the numbers ($\lceil k/2 \rceil$ elements).
- **`min_heap`**: Holds the larger half of the numbers ($\lfloor k/2 \rfloor$ elements).
- **`delayed` (hash map):** Tracks elements that fall outside the sliding window for lazy removal upon reaching the top of either heap.

```python
import heapq
from collections import defaultdict

def solution(nums: list[int], k: int) -> list[float]:
    """
    Calculates the median of each sliding window of size k in an integer array.

    Time Complexity: O(N log k), where N = len(nums). Each element is inserted
                     and popped from heaps at most a constant number of times.
    Space Complexity: O(N) auxiliary space in the worst case for tracking delayed
                      removals and active heap nodes.
    """
    if not nums or k <= 0 or k > len(nums):
        return []

    max_heap: list[int] = []  # Stores lower half (negated for max-heap behavior)
    min_heap: list[int] = []  # Stores upper half
    delayed: dict[int, int] = defaultdict(int)

    max_len = 0  # Number of valid elements in max_heap
    min_len = 0  # Number of valid elements in min_heap

    def prune(heap: list[int], is_max: bool) -> None:
        """Removes stale (deleted) elements from the top of the given heap."""
        while heap:
            val = -heap[0] if is_max else heap[0]
            if delayed[val] > 0:
                delayed[val] -= 1
                heapq.heappop(heap)
            else:
                break

    def rebalance() -> None:
        """Maintains the size balance invariant between max_heap and min_heap."""
        nonlocal max_len, min_len
        while max_len > min_len + 1:
            val = -heapq.heappop(max_heap)
            heapq.heappush(min_heap, val)
            max_len -= 1
            min_len += 1
            prune(max_heap, True)

        while max_len < min_len:
            val = heapq.heappop(min_heap)
            heapq.heappush(max_heap, -val)
            min_len -= 1
            max_len += 1
            prune(min_heap, False)

    result: list[float] = []

    for i, num in enumerate(nums):
        # 1. Push incoming element to appropriate heap
        prune(max_heap, True)
        if not max_heap or num <= -max_heap[0]:
            heapq.heappush(max_heap, -num)
            max_len += 1
        else:
            heapq.heappush(min_heap, num)
            min_len += 1

        # 2. Process lazy deletion for outgoing window element
        if i >= k:
            out_num = nums[i - k]
            prune(max_heap, True)
            if out_num <= -max_heap[0]:
                max_len -= 1
            else:
                min_len -= 1
            delayed[out_num] += 1
            prune(max_heap, True)
            prune(min_heap, False)

        # 3. Maintain size invariants
        rebalance()

        # 4. Extract median once window is fully formed
        if i >= k - 1:
            prune(max_heap, True)
            prune(min_heap, False)
            if k % 2 == 1:
                result.append(float(-max_heap[0]))
            else:
                result.append((-max_heap[0] + min_heap[0]) / 2.0)

    return result
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N \log k)$
  - Each of the $N$ numbers is pushed into and popped from a heap at most $O(1)$ times during window sliding and rebalancing.
  - Heap operations take $\mathcal{O}(\log k)$ time. Hash map operations take $\mathcal{O}(1)$ time.
- **Space Complexity:** $\mathcal{O}(N)$
  - Storing elements across the two heaps requires $\mathcal{O}(k)$ space.
  - The `delayed` hash map stores at most $\mathcal{O}(N - k)$ invalid elements before final garbage collection via `prune()`.
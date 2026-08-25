"""
Solution for: find_median_from_data_stream
"""

### Quality-Assurance Review & Audit Report

#### Executive Summary
The provided implementation correctly solves the **Find Median from Data Stream** task using a standard two-heap pattern. However, the `addNum` method contains redundant conditional branching (`if` statements) that increase execution path complexity and cognitive overhead.

#### Key Code Cleanups & Optimizations
1. **Simplified Balancing Logic**: Instead of manually comparing heap tops and checking multiple conditional rebalance boundaries, `addNum` can be streamlined into a deterministic 2-step process:
   - Always push `num` to `small` (max-heap), then move the max element from `small` to `large` (min-heap) to maintain ordering invariants.
   - If `large` has more elements than `small`, shift the top element back to `small` to maintain the invariant `len(small) >= len(large)`.
2. **Type Hints & Clean Formatting**: Added standard Python 3 type annotations (`num: int` -> `float`) and concise, informative docstrings detailing complexity guarantees.

---

### Optimized Python 3 Solution

```python
import heapq

class MedianFinder:
    """
    Data structure that maintains a running median from a stream of numbers
    using two heaps (a max-heap for the smaller half and a min-heap for the larger half).
    """

    def __init__(self):
        """
        Initializes the MedianFinder with two heaps:
        - self.small: max-heap (storing negated values) for the lower half of numbers.
        - self.large: min-heap for the upper half of numbers.
        
        Space Complexity: O(N) to store N elements from the stream.
        """
        self.small = []  # max-heap (stores negated integers)
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        """
        Adds a number from the data stream into the data structure.

        Time Complexity: O(log N) due to heap push and pop operations.
        Space Complexity: O(1) auxiliary space beyond heap storage.
        """
        # Step 1: Add to max-heap (small)
        val = -heapq.heappushpop(self.small, -num)
        
        # Step 2: Push the largest element of 'small' to min-heap (large)
        heapq.heappush(self.large, val)
        
        # Step 3: Maintain size invariant: len(small) >= len(large)
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        """
        Returns the median of all elements added so far.

        Time Complexity: O(1) constant-time lookup.
        Space Complexity: O(1) auxiliary space.
        """
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0
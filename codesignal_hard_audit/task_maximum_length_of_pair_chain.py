"""
Solution for: maximum_length_of_pair_chain
"""

### QA Audit & Task Review

**Task Analysis:**
The "Maximum Length of Pair Chain" problem is a variation of the Interval Scheduling Problem. The standard optimal approach uses a greedy algorithm: sorting pairs by their end value (`x[1]`) allows us to always choose the pair that leaves the maximum possible room for subsequent pairs.

**Code Audit:**
* **Correctness:** The provided greedy algorithm is optimal and correct.
* **Mutability Note:** `pairs.sort()` modifies the input list in-place. If preserving input data is a requirement, using `sorted()` or making a copy is preferable.
* **Performance:** $O(n \log n)$ time complexity due to sorting, which is optimal for this problem. $O(1)$ auxiliary space if sorting in-place (or $O(n)$ Timsort memory usage).

---

### Python 3 Solution

```python
from typing import List

def solution(pairs: List[List[int]]) -> int:
    """
    Calculates the maximum length of a pair chain using a greedy approach.

    Pairs are sorted by their ending values. We sequentially select pairs
    whose start value is strictly greater than the end value of the last 
    selected pair.

    Time Complexity:
        O(n log n) - Sorting 'n' pairs by their second element dominates execution.
    
    Space Complexity:
        O(n) - Python's Timsort algorithm uses O(n) auxiliary space.
        
    :param pairs: List of [a, b] pairs where a < b.
    :return: The length of the longest valid pair chain.
    """
    # Sort pairs by their second element (end value)
    sorted_pairs = sorted(pairs, key=lambda x: x[1])
    
    current_end = float('-inf')
    chain_length = 0
    
    for start, end in sorted_pairs:
        if start > current_end:
            chain_length += 1
            current_end = end
            
    return chain_length
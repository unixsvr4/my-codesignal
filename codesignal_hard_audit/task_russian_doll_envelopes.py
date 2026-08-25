"""
Solution for: russian_doll_envelopes
"""

### Quality Assurance Audit & Solution

#### Audit Summary
The algorithm provided in the task description uses the **Longest Increasing Subsequence (LIS)** dynamic programming approach combined with binary search (`bisect`). 

- **Key Technique**: Sorting the envelopes primarily by **width ascending** and secondarily by **height descending** solves the width tie issue. When two envelopes share the same width, sorting heights in descending order guarantees that standard LIS on heights will pick at most one envelope per width (since a smaller height cannot extend an increasing sequence starting from a larger height of the same width).
- **Time Complexity**: $O(N \log N)$ where $N$ is the number of envelopes (sorting takes $O(N \log N)$ and binary searches take $O(N \log N)$).
- **Space Complexity**: $O(N)$ auxiliary space to hold the LIS array (`tails`).

---

### Python 3 Implementation

```python
from bisect import bisect_left
from typing import List


def solution(envelopes: List[List[int]]) -> int:
    """
    Calculates the maximum number of envelopes that can be nested (Russian dolled).

    Sorting strategy:
    - Widths are sorted in ascending order.
    - Heights are sorted in descending order when widths are equal to ensure
      that envelopes with identical widths are not treated as valid candidates
      for nesting within one another.

    Time Complexity:
        O(N log N) where N is the number of envelopes.
        Sorting takes O(N log N) time, and processing each envelope takes
        O(log N) time via binary search.

    Space Complexity:
        O(N) to store the `tails` array for the LIS algorithm and internal sort.

    :param envelopes: List of [width, height] pairs.
    :return: Maximum number of nested envelopes.
    """
    if not envelopes:
        return 0

    # Sort by width ascending, then by height descending for ties
    envelopes.sort(key=lambda x: (x[0], -x[1]))

    # Longest Increasing Subsequence (LIS) on heights
    tails = []
    for _, height in envelopes:
        idx = bisect_left(tails, height)
        if idx == len(tails):
            tails.append(height)
        else:
            tails[idx] = height

    return len(tails)
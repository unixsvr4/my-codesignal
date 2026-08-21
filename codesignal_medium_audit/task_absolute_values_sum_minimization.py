"""
Solution for: absolute_values_sum_minimization
"""

### QA Audit Report & Solution

**Task Name:** Absolute Values Sum Minimization  
**Audit Finding:** The logic provided `a[(len(a) - 1) // 2]` is mathematically optimal for sorted arrays. 

#### Mathematical Justification:
- The median of a dataset minimizes the sum of absolute deviations $\sum |a[i] - x|$.
- For an odd length $n$, the unique median is at index $\lfloor (n-1)/2 \rfloor$.
- For an even length $n$, any value within the closed interval $[a[n/2 - 1], a[n/2]]$ minimizes the sum. To satisfy the constraint of choosing the *smallest* element among candidates, the lower median index $n/2 - 1$, which corresponds to $(n-1)//2$, must be selected.

---

### Clean Python 3 Implementation

```python
def solution(a: list[int]) -> int:
    """Finds the element in a sorted array that minimizes the sum of absolute differences.

    Time Complexity: O(1) - Constant time lookups via direct index access.
    Space Complexity: O(1) - Auxiliary space is O(1) as no additional allocations are made.

    :param a: A non-empty sorted list of integers.
    :return: The element minimizing the total sum of absolute differences.
             If multiple elements achieve the minimum, returns the smallest one.
    """
    return a[(len(a) - 1) // 2]
```
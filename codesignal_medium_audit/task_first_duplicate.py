"""
Solution for: first_duplicate
"""

### Audit Assessment & Optimization Report

**Task Name:** First Duplicate  
**Audit Findings:**  
The existing reference implementation uses an auxiliary `set()` to track visited elements. While this achieves an optimal $O(n)$ time complexity, it utilizes $O(n)$ extra space. Given the problem constraint that array elements are bounded between $1$ and $n$ (where $n$ is the length of the array), we can optimize the auxiliary space complexity down to $O(1)$ by utilizing the array itself as an in-place hash map (via sign manipulation).

---

### Optimized Python 3 Solution

```python
def solution(a: list[int]) -> int:
    """Finds the first duplicate value with the minimal index of its second occurrence.

    Time Complexity: O(n) - Single pass through the list of length n.
    Space Complexity: O(1) - Operates in-place by toggling signs of elements.

    :param a: List of integers where 1 <= a[i] <= len(a).
    :return: The first repeated integer, or -1 if all elements are unique.
    """
    for num in a:
        index = abs(num) - 1
        if a[index] < 0:
            return abs(num)
        a[index] = -a[index]

    return -1
```

---

### Key Improvements
1. **Space Optimization:** Reduced extra space usage from $O(n)$ to $O(1)$ auxiliary space by encoding visited state as negative signs at 0-based indices corresponding to element values.
2. **Type Annotations & PEP 8 Compliance:** Added type hints (`list[int] -> int`) and enterprise-ready docstrings for maintainability and automated documentation generation.
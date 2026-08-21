"""
Solution for: count_unique_elements
"""

Here is the clean, production-ready Python 3 solution for the `countUniqueElements` task.

```python
from typing import List


def count_unique_elements(nums: List[int]) -> int:
    """Calculates the number of distinct elements present in the given list.

    Time Complexity: O(N), where N is the length of `nums`, as constructing
                     a hash set requires traversing the list once.
    Space Complexity: O(U), where U is the number of distinct elements (U <= N),
                      to store the elements in the set.

    :param nums: List[int] - An array of integers.
    :return: int - The count of unique/distinct integers in `nums`.
    """
    return len(set(nums))
```

### Audit & Quality Assurance Summary
- **Correctness**: Constructing a set removes duplicate values, and returning `len(set(nums))` accurately counts the number of distinct elements. Edge cases like empty arrays (`nums = []`) naturally return `0`.
- **Performance**: Set construction in Python is implemented in C (hash table), providing optimal average $O(N)$ time complexity and $O(N)$ auxiliary space complexity, comfortably fitting within the $10^5$ input bound.
- **Dependencies**: Uses standard Python standard library constructs only (`typing.List`).
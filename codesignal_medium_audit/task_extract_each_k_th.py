"""
Solution for: extract_each_k_th
"""

Here is the audited and optimized Python 3 solution for the **Extract Each K-th** task.

```python
def solution(inputArray: list[int], k: int) -> list[int]:
    """
    Removes every k-th element (1-based index) from the given array.

    Time Complexity: O(n)
        Iterates through the list of length n exactly once.
    
    Space Complexity: O(n)
        Creates a new list containing at most n elements (specifically n - n // k elements).

    :param inputArray: List of elements to filter.
    :param k: The step integer indicating every k-th element to remove (k >= 1).
    :return: A new list with every k-th element removed.
    """
    return [element for index, element in enumerate(inputArray, start=1) if index % k != 0]
```

### Key Technical Notes:
1. **Efficiency**: The list comprehension achieves optimal $O(n)$ time complexity in CPython by leveraging built-in memory allocation and fast `enumerate` iteration.
2. **Readability & Standards**: Added explicit type hints (`list[int]`, `int`) and descriptive variable names (`element`, `index`) following PEP 8 guidelines.
3. **Edge Cases Handled Automatically**:
   - `k = 1`: Removes all elements and returns `[]`.
   - `k > len(inputArray)`: Retains all elements without index out-of-bounds errors.
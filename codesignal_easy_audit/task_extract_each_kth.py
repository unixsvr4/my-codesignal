"""
Solution for: extract_each_kth
"""

Here is the optimized and clean Python 3 solution for the `extractEachKth` task.

```python
def solution(inputArray: list[int], k: int) -> list[int]:
    """
    Removes every k-th element from inputArray using 1-based indexing.

    :param inputArray: List of integers to process.
    :param k: The step interval for element removal (1 <= k <= 1000).
    :return: A new list with every k-th element removed.

    Time Complexity: O(n) where n is the length of inputArray, as we iterate through the array once.
    Space Complexity: O(n) to construct and return the filtered list (O(1) auxiliary space).
    """
    return [element for idx, element in enumerate(inputArray) if (idx + 1) % k != 0]
```
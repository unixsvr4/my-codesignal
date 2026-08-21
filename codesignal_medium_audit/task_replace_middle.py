"""
Solution for: replace_middle
"""

Here is the optimized and clean Python 3 solution for the **Replace Middle** task.

```python
def solution(arr: list[int]) -> list[int]:
    """Replaces the two middle elements of an even-length array with their sum.

    If the array length is odd, the array is returned unchanged.
    For even-length arrays, slice assignment is used to update the array in-place.

    Time Complexity: O(n) where n is the length of the array, required for shifting elements.
    Space Complexity: O(1) auxiliary space, as modification is performed in-place.
    """
    n = len(arr)
    if n % 2 == 0:
        mid = n // 2
        arr[mid - 1 : mid + 1] = [arr[mid - 1] + arr[mid]]

    return arr
```
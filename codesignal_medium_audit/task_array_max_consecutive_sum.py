"""
Solution for: array_max_consecutive_sum
"""

### Audit & Review Summary

* **Task Validity**: The task is a classic fixed-size sliding window problem.
* **Algorithm**: The sliding window technique achieves optimal time complexity $O(n)$ and auxiliary space complexity $O(1)$.
* **Optimization Note**: Avoiding Python's built-in `max()` function within the sliding window loop reduces function-call overhead, optimizing execution time for large arrays.

---

### Optimized Python 3 Solution

```python
def solution(inputArray: list[int], k: int) -> int:
    """Calculates the maximum sum of any k consecutive elements in an array.

    Time Complexity:
        O(n), where n is the length of `inputArray`.
        - The initial slice sum takes O(k) time.
        - The sliding window loop iterates (n - k) times with O(1) operations per iteration.
        - Total time: O(k) + O(n - k) = O(n).

    Space Complexity:
        O(1) auxiliary space.
        - Only a fixed number of integer variables are maintained in memory.

    :param inputArray: Array of integers to process.
    :param k: Number of consecutive elements to sum.
    :return: The maximum sum of k consecutive elements.
    """
    # Calculate the initial window sum of the first k elements
    current_sum = sum(inputArray[:k])
    max_sum = current_sum

    # Slide the window across the array, updating sum in O(1) per step
    for i in range(k, len(inputArray)):
        current_sum += inputArray[i] - inputArray[i - k]
        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum
```
"""
Solution for: array_max_consecutive_sum
"""

```python
def arrayMaxConsecutiveSum(inputArray: list[int], k: int) -> int:
    """
    Calculates the maximal possible sum of 'k' consecutive elements in the given array
    using a sliding window approach.

    Time Complexity: O(N)
        Where N is the length of `inputArray`. We compute the sum of the first `k` 
        elements in O(k) time and then slide the window across the rest of the array 
        in O(N - k) time, resulting in an overall linear time complexity.

    Space Complexity: O(1)
        Only a constant amount of extra memory is used to store current and maximal sums.
    """
    current_sum = sum(inputArray[:k])
    max_sum = current_sum

    for i in range(k, len(inputArray)):
        current_sum += inputArray[i] - inputArray[i - k]
        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum


# Alias function name to fit common CodeSignal entry points
solution = arrayMaxConsecutiveSum
```
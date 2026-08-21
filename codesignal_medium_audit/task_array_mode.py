"""
Solution for: array_mode
"""

### Code Review & Audit Assessment

The reference implementation is correct in logic, but it makes multiple redundant passes over the frequency dictionary:
1. `max(count.values())` scans all frequencies to find the maximum.
2. List comprehension `[k for k, v in count.items() if v == max_freq]` creates an intermediate list of all mode candidates.
3. `min(modes)` iterates through the candidates list to find the minimum value.

### Optimized Python 3 Solution

We can optimize this to a single pass over the unique elements using Python's `min()` function with a custom tuple key. By keying each item `(element, frequency)` as `(-frequency, element)`, `min()` will:
1. Prioritize elements with the highest frequency (since higher frequency results in a smaller negative number).
2. Break ties by picking the smallest element value.

```python
from collections import Counter

def solution(a: list[int]) -> int:
    """
    Finds the mode (most frequent element) of the array.
    If there are multiple modes, returns the smallest one.

    Time Complexity: O(N), where N is the length of array `a`.
                     - O(N) to build the frequency map using `Counter`.
                     - O(U) to find the minimum key, where U is the number of unique elements (U <= N).
    Space Complexity: O(U), where U is the number of unique elements stored in the Counter dictionary.
    """
    count = Counter(a)
    # Minimize (-frequency, value) -> Maximizes frequency, minimizes element value on ties
    return min(count.items(), key=lambda item: (-item[1], item[0]))[0]
```
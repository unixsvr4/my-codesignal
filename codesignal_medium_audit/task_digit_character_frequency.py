"""
Solution for: digit_character_frequency
"""

### Audit & QA Review

The provided reference implementation is logically correct and handles tie-breaking appropriately by scanning the original string from left to right. 

To improve maintainability and adherence to enterprise Python standards, the implementation below includes type hints, a standard function docstring detailing time and space complexities, and clean variable naming.

---

### Python 3 Solution

```python
from collections import Counter


def solution(s: str) -> str:
    """Finds the character that appears most frequently in a string.

    In the event of a tie in frequency, returns the character that appears
    first in the original string.

    Time Complexity:
        O(N) - Traversing the string to build the frequency map and
        subsequently finding the first character matching max_freq takes
        linear time with respect to the length of string `s`.

    Space Complexity:
        O(U) - Stores frequencies for unique characters. Since input characters
        are limited to digits and letters (at most 62 unique alphanumeric
        characters), space complexity is effectively O(1).
    """
    counts = Counter(s)
    max_freq = max(counts.values())

    for char in s:
        if counts[char] == max_freq:
            return char
```
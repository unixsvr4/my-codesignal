"""
Solution for: strings_construction
"""

Here is the clean, production-ready Python 3 solution for the **Strings Construction** task.

```python
from collections import Counter


def solution(a: str, b: str) -> int:
    """Calculates how many full instances of string `a` can be constructed

    using characters from string `b`.

    Time Complexity: O(|a| + |b|) where |a| and |b| are the lengths of strings
    a and b.
                    Counting characters in both strings takes linear time.
    Space Complexity: O(U) where U is the number of unique characters in strings
    a and b
                     (O(1) auxiliary space assuming a fixed alphabet size like
                     ASCII/lowercase English).
    """
    count_a = Counter(a)
    count_b = Counter(b)

    # For every character required by `a`, compute how many times `b` can supply it,
    # then take the limiting factor (minimum integer division).
    return min(count_b[char] // count_a[char] for char in count_a)
```

### Key Highlights:
1. **Efficiency**: Counting characters requires a single pass through both `a` and `b` ($O(|a| + |b|)$ time).
2. **Robustness**: Accessing missing keys on a `Counter` instance safely defaults to `0`, handling cases where string `b` lacks characters present in `a` without raising `KeyError` exceptions.
3. **Clean Code**: Uses standard library functionality without unnecessary external overhead or manual frequency array allocations.
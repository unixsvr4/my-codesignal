"""
Solution for: is_beautiful_string
"""

### Code Review & Audit Assessment

The provided solution is logically correct and achieves the optimal time and space complexity. Since Python's `collections.Counter` defaults to `0` for missing keys, it safely handles characters that do not appear in `inputString`.

#### Key Highlights:
1. **Time Complexity**: $\mathcal{O}(N)$, where $N$ is the length of `inputString`. Counting characters takes $\mathcal{O}(N)$ time, and comparing the counts across the 26 fixed lowercase English letters takes $\mathcal{O}(1)$ time.
2. **Space Complexity**: $\mathcal{O}(1)$ auxiliary space. The `Counter` object stores at most 26 unique character-count pairs, which is bounded by a constant alphabet size.

---

### Optimized Python 3 Solution

Here is a clean, idiomatic Python 3 version with type hints and docstrings:

```python
from collections import Counter
import string


def solution(inputString: str) -> bool:
    """Checks if a string is 'beautiful' (letter frequencies are non-increasing from 'a' to 'z').

    Time Complexity: O(N), where N is the length of inputString.
    Space Complexity: O(1), as the frequency map stores at most 26 character counts.
    """
    counts = Counter(inputString)
    freqs = [counts[char] for char in string.ascii_lowercase]

    # Verify that each character frequency is <= the previous character's frequency
    return all(prev >= curr for prev, curr in zip(freqs, freqs[1:]))
```
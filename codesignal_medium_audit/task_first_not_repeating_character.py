"""
Solution for: first_not_repeating_character
"""

Here is the optimized, production-ready Python 3 solution adhering to enterprise quality-assurance standards.

### Optimized Solution

```python
from collections import Counter

def solution(s: str) -> str:
    """
    Finds the first non-repeating character in the given string.

    Args:
        s (str): The input string containing characters.

    Returns:
        str: The first character with a frequency of 1, or '_' if all characters repeat.

    Time Complexity:
        O(N) - Single pass to build frequency counts where N is the length of `s`.
        Iterating over the dictionary keys takes O(K) time, where K is the number 
        of unique characters (K <= N, K <= 26 for English lowercase letters).

    Space Complexity:
        O(K) - Uses auxiliary space proportional to the number of unique characters.
        O(1) auxiliary space under the constraint of a fixed alphabet size (e.g., 26 letters).
    """
    counts = Counter(s)
    
    # Python 3.7+ dicts preserve insertion order.
    # Iterating over counts.items() avoids re-scanning the full string 's'.
    for char, count in counts.items():
        if count == 1:
            return char
            
    return '_'
```

### Key Optimization Highlights:
1. **Iterating Over Unique Keys (`counts.items()`)**: The original solution re-iterates over every character in string `s` ($N$ iterations). By leveraging Python 3.7+ insertion-ordered dictionaries, iterating over `counts.items()` executes at most $K$ times (where $K \le 26$ for lowercase English letters), reducing redundant lookup operations on repetitive characters.
2. **Type Hinting & Clean Docstrings**: Added explicit parameter and return type annotations alongside formal complexity analysis for maintainability and automated static analysis tools (e.g., `mypy`).
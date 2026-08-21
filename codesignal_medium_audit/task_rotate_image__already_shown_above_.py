"""
Solution for: rotate_image__already_shown_above_
"""

An optimized, clean Python 3 implementation for **Is Crypt Solution**.

### Python 3 Solution

```python
def solution(crypt: list[str], solution: list[list[str]]) -> bool:
    """
    Checks whether a given cryptarithm solution is valid.

    Time Complexity: O(L) where L is the total number of characters across all words in `crypt`.
                     Given input limits, this operates in effectively O(1) time.
    Space Complexity: O(C) where C is the number of distinct character mappings (at most 26).
                      Effectively O(1) auxiliary space.
    """
    mapping = dict(solution)
    numbers = []

    for word in crypt:
        # Check for invalid leading zero (a word longer than 1 character starting with '0')
        if mapping[word[0]] == '0' and len(word) > 1:
            return False
        
        # Convert mapped string to integer
        val = int("".join(mapping[char] for char in word))
        numbers.append(val)

    return numbers[0] + numbers[1] == numbers[2]
```

### Key Considerations & Edge Cases
1. **Leading Zero Rule**: A word of length $> 1$ starting with `'0'` is invalid and immediately triggers a early exit (`False`). Single-character words mapped to `'0'` remain valid (value `0`).
2. **Efficiency**: `dict(solution)` allows $O(1)$ character lookups. Concatenating digits and converting via `int()` avoids repetitive arithmetic operations.
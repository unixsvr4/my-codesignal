"""
Solution for: find_substrings
"""

Here is an optimized, clean Python 3 solution audited for accuracy and efficiency.

### Optimized Solution

```python
from typing import List


def solution(words: List[str], parts: List[str]) -> List[str]:
    """Formats words by surrounding their optimal matching substring with square brackets.

    Matching Criteria:
    1. Longest matching substring from `parts`.
    2. Leftmost occurrence (smallest start index) in case of a tie in length.

    Time Complexity:
        O(P * K + W * L^2) where:
        - P is len(parts), K is max part length
        - W is len(words), L is max word length
        Since word lengths are typically small (L <= 30), lookup and slicing run in O(W) time.

    Space Complexity:
        O(P * K) auxiliary space to store unique parts in a hash set, plus O(W * L) for result.
    """
    parts_set = set(parts)
    if not parts_set:
        return words

    max_part_len = max(len(p) for p in parts_set)

    result = []
    for word in words:
        word_len = len(word)
        found = False

        # Search lengths in descending order to guarantee longest match first
        for length in range(min(word_len, max_part_len), 0, -1):
            # Search indices in ascending order to guarantee leftmost match first
            for i in range(word_len - length + 1):
                sub = word[i : i + length]
                if sub in parts_set:
                    result.append(f"{word[:i]}[{sub}]{word[i + length:]}")
                    found = True
                    break
            if found:
                break

        if not found:
            result.append(word)

    return result
```

### Key Optimizations & Audit Notes
1. **Short-Circuit Logic**: By iterating length in **descending** order (`max_part_len` down to `1`) and starting index `i` in **ascending** order (`0` to `word_len - length`), the *very first match* encountered is mathematically guaranteed to be the optimal match (longest, then leftmost). Both loops break immediately upon finding a match, skipping all remaining iterations for that word.
2. **Search Boundary Pruning**: The outer loop starts at `min(word_len, max_part_len)`, preventing useless checks for substring lengths greater than the word itself.
3. **Lookup Optimization**: Converting `parts` into a `set` guarantees $O(1)$ average-time substring membership checks.
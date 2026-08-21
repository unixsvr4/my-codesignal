"""
Solution for: beautiful_string__variant_
"""

### Audit Summary & Findings

1. **Unused Import**: The original code imported `Counter` from `collections` but did not utilize it.
2. **Correctness & Greedy Strategy**: The greedy approach is optimal. To minimize deletions, earlier letters in the alphabet should maintain as high a count as possible. Updating `counts[i] = min(counts[i], counts[i-1])` sequentially guarantees $count('a') \ge count('b') \ge \dots \ge count('z')$ with minimal character removals.
3. **Efficiency**: Single pass over $s$ to accumulate frequencies ($O(N)$), followed by a fixed 25-iteration loop ($O(1)$). Auxiliary space is strictly $O(1)$ due to the fixed 26-element array.

---

### Optimized Python 3 Solution

```python
def solution(s: str) -> int:
    """Calculates the minimum character deletions to make a string 'beautiful'.
    
    A string is defined as 'beautiful' if no letter appears more frequently
    than the letter preceding it in the English alphabet 
    (i.e., count('a') >= count('b') >= ... >= count('z')).

    Time Complexity: O(N), where N is the length of the string s.
    Space Complexity: O(1) auxiliary space (fixed-size array of 26 integers).
    """
    counts = [0] * 26
    offset = ord('a')
    
    for char in s:
        counts[ord(char) - offset] += 1

    deletions = 0
    for i in range(1, 26):
        if counts[i] > counts[i - 1]:
            deletions += counts[i] - counts[i - 1]
            counts[i] = counts[i - 1]

    return deletions
```
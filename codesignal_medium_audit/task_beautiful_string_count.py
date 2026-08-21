"""
Solution for: beautiful_string_count
"""

### Audit Report

#### Identified Issues in Original Implementation:
1. **Reverse Iteration Flaw:** The original code iterates backwards from `'z'` (`i = 25`) down to `'b'` (`i = 1`). Modifying `counts[i]` based on `counts[i-1]` before `counts[i-1]` itself is reduced leads to invalid states where a later letter retains a higher count than a preceding letter after `counts[i-1]` is subsequently decreased.
2. **Incorrect Reduction Logic (`- 1`):** Using `counts[i-1] - 1` forces a strictly smaller count (`counts[i] < counts[i-1]`). The task specifies that no letter appears *more times* than the previous letter, meaning equal frequencies (`counts[i] <= counts[i-1]`) are completely valid.

---

### Optimized Python 3 Solution

```python
def solution(s: str) -> int:
    """Calculates the minimum number of character deletions required to make a string beautiful.

    A string is defined as "beautiful" if no letter in the alphabet appears more times
    than its preceding letter (i.e., count('a') >= count('b') >= ... >= count('z')).

    Time Complexity:
        O(N), where N is the length of the string `s`. We traverse the string once
        to build character frequencies, followed by a fixed 25-step iteration.

    Space Complexity:
        O(1) auxiliary space, as we maintain a fixed-size array of 26 integers for
        alphabet character counts.

    Args:
        s (str): The input string consisting of lowercase English letters.

    Returns:
        int: The minimum number of deletions needed.
    """
    counts = [0] * 26
    for char in s:
        counts[ord(char) - ord('a')] += 1

    deletions = 0
    max_allowed = counts[0]

    for count in counts[1:]:
        if count > max_allowed:
            deletions += count - max_allowed
        else:
            max_allowed = count

    return deletions
```
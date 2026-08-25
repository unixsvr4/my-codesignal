"""
Solution for: minimum_window_substring
"""

Here is an audited, highly optimized, and clean Python 3 solution for **Minimum Window Substring**.

### Code Implementation

```python
from collections import Counter

def solution(s: str, t: str) -> str:
    """
    Finds the minimum window substring in `s` containing all characters of `t`.

    Time Complexity: O(|s| + |t|)
        - O(|t|) to construct character frequency counts for target `t`.
        - O(|s|) sliding window traversal, where `left` and `right` pointers 
          advance at most |s| times.

    Space Complexity: O(|\Sigma|)
        - O(|\Sigma|) auxiliary space to store character counts, where \Sigma is 
          the number of unique characters in `s` and `t` (bounded by alphabet size).
    """
    if not s or not t or len(s) < len(t):
        return ""

    # Frequency count of target characters
    target_counts = Counter(t)
    required_unique = len(target_counts)

    # Window tracking variables
    window_counts = {}
    formed_unique = 0
    left = 0
    
    # Track the minimal window as tuple: (length, left_index, right_index)
    min_window = (float('inf'), 0, 0)

    for right, char in enumerate(s):
        # Expand window by including character at right pointer
        window_counts[char] = window_counts.get(char, 0) + 1

        # Check if current character frequency matches target requirement
        if char in target_counts and window_counts[char] == target_counts[char]:
            formed_unique += 1

        # Shrink window from the left as long as all required target chars are present
        while formed_unique == required_unique:
            current_len = right - left + 1
            if current_len < min_window[0]:
                min_window = (current_len, left, right)

            # Character leaving the window
            left_char = s[left]
            window_counts[left_char] -= 1

            if left_char in target_counts and window_counts[left_char] < target_counts[left_char]:
                formed_unique -= 1

            left += 1

    min_len, start, end = min_window
    return "" if min_len == float('inf') else s[start:end + 1]
```

### Audit & Optimization Summary
1. **Algorithmic Correctness**: Implements the standard two-pointer sliding window algorithm using a `formed_unique` counter, eliminating edge-case bugs present in informal pointer manipulations.
2. **Early Exit Optimization**: Immediately returns `""` if `len(s) < len(t)`, reducing redundant initializations.
3. **Memory & Lookups**: Avoids modifying target frequency tables directly, ensuring clean lookup states and minimizing dictionary mutation overhead.
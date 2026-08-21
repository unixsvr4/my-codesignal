"""
Solution for: longest_word
"""

### Code Audit Summary

The proposed solution using `re.findall` and `max(..., key=len)` is functionally correct for most inputs, as Python's `max()` function is guaranteed to be stable (it preserves the first maximum element encountered in case of ties). However, from a memory efficiency and enterprise QA perspective, `re.findall` allocates a new list containing all matched word strings in memory before finding the maximum.

### Optimized Solution

We can optimize memory usage by using `re.finditer()`. This streams regex matches as lightweight match objects and avoids string slicing during comparison by computing length directly from match character indices (`m.end() - m.start()`). The output string is materialized only once for the winning match.

```python
import re

def solution(text: str) -> str:
    """
    Finds and returns the first longest word (maximal consecutive sequence of English letters)
    in the provided text.

    :param text: Input string containing letters, digits, spaces, and punctuation.
    :return: The first longest word, or an empty string if no letters are present.

    Time Complexity: O(N) where N is the length of `text`.
    Space Complexity: O(N) worst-case to store the result string slice (O(1) auxiliary space).
    """
    # Stream match objects across the text string
    matches = re.finditer(r'[A-Za-z]+', text)
    
    # Python's max() preserves the first occurrence when key values tie
    longest_match = max(matches, key=lambda m: m.end() - m.start(), default=None)
    
    return longest_match.group(0) if longest_match is not None else ""
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$, where $N$ is the length of `text`.
  - The regular expression engine performs a single linear scan over the string $\mathcal{O}(N)$.
  - `max()` iterates over match positions once and computes length via integer subtraction ($m.\text{end}() - m.\text{start}()$) in $\mathcal{O}(1)$ time per match.
- **Space Complexity:** $\mathcal{O}(N)$ worst-case.
  - `re.finditer` returns an iterator yielding match objects lazily, requiring $\mathcal{O}(1)$ auxiliary space.
  - The only significant memory allocated is the final string slice returned by `group(0)`.

---

### Edge Cases Audited

1. **Ties in Length:** Python's `max()` guarantees stability; the first word of maximum length encountered from left to right is returned.
2. **No English Letters:** If the input contains only digits/symbols (e.g., `"12345 !@#$"`), `max()` falls back to `default=None` and safely returns `""`.
3. **Mixed Case & Punctuation:** `[A-Za-z]+` correctly segments words separated by non-letter characters (e.g., `"doc-string_test"` $\rightarrow$ `["doc", "string", "test"]`).
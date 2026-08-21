"""
Solution for: is_mac48_address
"""

### QA Audit & Review

The provided implementation is logically functional for standard hexadecimal parsing, but contains two key issues relative to the specific CodeSignal problem requirements and performance best practices:

1. **Specification Mismatch (Case Sensitivity):** CodeSignal's *Is MAC48 Address* task explicitly restricts hexadecimal characters to uppercase `0-9` and `A-F`. Including lowercase `a-f` in `hex_digits` will cause test failures on edge cases expecting lowercase digits to be flagged as invalid.
2. **Performance Optimization:** Creating dynamic sub-lists/iterators via `.split('-')` and `all(...)` introduces unnecessary allocation overhead. Since a valid MAC-48 address must strictly be 17 characters long with dynamic slicing, an early length check and structured index validation yields optimal execution time ($O(1)$) and zero memory allocation ($O(1)$ space).

---

### Optimized Python 3 Solution

```python
def solution(inputString: str) -> bool:
    """
    Checks whether a given string is a valid MAC-48 address.

    A valid MAC-48 address consists of six groups of two uppercase 
    hexadecimal digits (0-9, A-F) separated by hyphens (-).

    Time Complexity: O(1) - Performs a constant number of character checks (max 17).
    Space Complexity: O(1) - Operates in constant extra space without allocations.
    """
    # Valid MAC-48 address must be exactly 17 characters (12 hex digits + 5 hyphens)
    if len(inputString) != 17:
        return False

    # Check hyphen positions (indices 2, 5, 8, 11, 14)
    if inputString[2::3] != "-----":
        return False

    # Uppercase hexadecimal character set
    valid_hex = set("0123456789ABCDEF")

    # Validate non-hyphen characters
    for i in range(17):
        if i % 3 != 2 and inputString[i] not in valid_hex:
            return False

    return True
```
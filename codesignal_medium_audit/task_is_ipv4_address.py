"""
Solution for: is_ipv4_address
"""

### Quality Assurance Audit Report

#### Issues Identified in Provided Code:
1. **Unicode Edge Case / Potential Crash (`ValueError`)**: 
   The `str.isdigit()` method returns `True` for certain non-ASCII numeric Unicode characters (e.g., superscripts like `'1²'`). When passed to `int()`, these characters raise an unhandled `ValueError`.
2. **Missing Input Bounds Optimization**: 
   An IPv4 octet cannot exceed 3 characters in length. Pre-checking character length (`1 <= len(part) <= 3`) avoids unnecessarily processing oversized substrings.

---

### Optimized Python 3 Solution

```python
def solution(inputString: str) -> bool:
    """
    Validates if a given string is a valid IPv4 address.

    An IPv4 address must consist of four dot-separated octets [0-255]
    with no leading zeros (unless the octet is '0') and containing only ASCII digits.

    Time Complexity: O(N) where N is the length of inputString (bounded to O(1) as valid IPv4 is <= 15 chars).
    Space Complexity: O(N) to store the split parts (bounded to O(1)).
    """
    parts = inputString.split('.')
    if len(parts) != 4:
        return False

    for part in parts:
        # Each octet length must be between 1 and 3 characters
        if not (1 <= len(part) <= 3):
            return False

        # Ensure all characters are strictly standard ASCII digits ('0'-'9')
        if not (part.isdigit() and part.isascii()):
            return False

        # Reject leading zeros for numbers with length > 1 (e.g., "01", "00")
        if len(part) > 1 and part[0] == '0':
            return False

        # Octet value must be within range [0, 255]
        if int(part) > 255:
            return False

    return True
```
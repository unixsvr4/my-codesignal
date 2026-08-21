"""
Solution for: first_digit
"""

### Quality Assurance Audit & Task Review

**Task:** First Digit  
**Status:** Approved (Low Complexity / Basic String Traversal)  
**Audit Summary:**  
The task objective is simple and straightforward: locate the first ASCII digit (`'0'` through `'9'`) in a given string. Linear scanning from left to right offers the optimal theoretical bound ($O(n)$ time in the worst case, $O(1)$ auxiliary space), as every character up to the first digit must be inspected.

---

### Python 3 Implementation

```python
def solution(inputString: str) -> str:
    """Finds the leftmost digit in the given string.

    Args:
        inputString (str): The input string containing alphanumeric and/or
          special characters.

    Returns:
        str: The first digit character encountered from the left.

    Time Complexity:
        O(n) - where n is the length of `inputString`. The function returns
        immediately upon encountering the first digit, taking O(1) in the best
        case and O(n) in the worst case.

    Space Complexity:
        O(1) - Auxiliary space is constant as no additional data structures are
        allocated.
    """
    for char in inputString:
        if char.isdigit():
            return char

    return ""
```
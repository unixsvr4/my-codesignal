"""
Solution for: longest_digits_prefix
"""

```python
def solution(inputString: str) -> str:
    """Finds the longest prefix of a given string consisting exclusively of digits.

    Time Complexity: O(N), where N is the length of inputString. We iterate
    through the string at most once.
    Space Complexity: O(1) auxiliary space (excluding the returned substring slice).

    :param inputString: str - The input string to evaluate.
    :return: str - The longest leading substring of digits, or an empty string.
    """
    for index, char in enumerate(inputString):
        if not char.isdigit():
            return inputString[:index]
    return inputString
```

### Audit & Optimization Notes
- **Memory Efficiency**: Avoids dynamic array allocation (`list.append`) and string joining overhead by slicing the string directly at the first non-digit boundary.
- **Early Exit**: Returns immediately upon encountering the first non-digit character, achieving optimal average-case execution time.
- **Edge Cases Handled**:
  - Empty input string (`""` -> returns `""`).
  - No leading digits (`"abc"` -> returns `""`).
  - Entire string is numeric (`"12345"` -> returns `"12345"`).
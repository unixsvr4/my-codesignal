"""
Solution for: sum_up_numbers
"""

```python
import re


def sumUpNumbers(inputString: str) -> int:
    """Calculates the sum of all contiguous digit sequences in inputString.

    Time Complexity: O(N) where N is the length of inputString, as re.findall
                     scans the string in a single linear pass.
    Space Complexity: O(N) to store the extracted digit substrings in memory.

    :param inputString: The input string containing text and numbers.
    :return: The integer sum of all numbers found in the input string.
    """
    return sum(map(int, re.findall(r"\d+", inputString)))
```
"""
Solution for: alphabetic_shift
"""

```python
def solution(inputString: str) -> str:
    """Replaces each character in the input string with the next character in the English alphabet.

    'z' wraps around to 'a'.

    Time Complexity: O(N) where N is the length of inputString.
    Space Complexity: O(N) to construct and store the resulting shifted string.
    """
    shifted_chars = [
        chr((ord(char) - ord("a") + 1) % 26 + ord("a")) for char in inputString
    ]
    return "".join(shifted_chars)
```
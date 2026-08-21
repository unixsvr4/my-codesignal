"""
Solution for: longest_digits_prefix
"""

```python
def longestDigitsPrefix(inputString: str) -> str:
    """
    Finds the longest prefix of a given string that consists of only digits.

    Iterates through the input string character by character from the beginning.
    If a character is a digit, it's appended to a list. The iteration stops
    as soon as a non-digit character is encountered. Finally, the characters
    collected in the list are joined to form the resulting prefix string.

    Args:
        inputString: The string to analyze.
                     Constraints: 0 <= inputString.length <= 100

    Returns:
        The longest prefix of 'inputString' consisting of only digits.

    Time Complexity:
        O(N), where N is the length of `inputString`.
        The function iterates through the string at most once.
        `char.isdigit()` is an O(1) operation.
        `list.append()` is O(1) amortized.
        `"".join()` takes O(N) time in the worst case (when all characters are digits).

    Space Complexity:
        O(N), where N is the length of `inputString`.
        In the worst case (when all characters are digits), a list of N characters
        is created to store the prefix before joining them into a string.
    """
    digits_prefix_chars = []
    for char in inputString:
        if char.isdigit():
            digits_prefix_chars.append(char)
        else:
            # Stop at the first non-digit character
            break
    return "".join(digits_prefix_chars)

```
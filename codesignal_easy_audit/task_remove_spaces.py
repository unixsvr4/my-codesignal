"""
Solution for: remove_spaces
"""

```python
def removeSpaces(inputString: str) -> str:
    """
    Removes all occurrences of the space character from a given string.

    This function efficiently constructs a new string by replacing all space
    characters (' ') with an empty string (''). It leverages Python's built-in
    `str.replace()` method, which is highly optimized for this operation.

    Args:
        inputString: The string from which to remove spaces.
                     It consists of English letters and spaces.
                     Constraints: 0 <= inputString.length <= 10^5.

    Returns:
        A new string with all space characters removed.

    Examples:
        >>> removeSpaces("hello world")
        "helloworld"
        >>> removeSpaces("a b c")
        "abc"
        >>> removeSpaces("  test  ")
        "test"
        >>> removeSpaces("nospaces")
        "nospaces"
        >>> removeSpaces("")
        ""

    Time Complexity:
        O(N), where N is the length of `inputString`.
        The `str.replace()` method typically involves a single pass over the
        string to identify and replace characters.

    Space Complexity:
        O(N), where N is the length of `inputString`.
        In the worst case (when no spaces are present), a new string of length N
        is created to store the result. If there are spaces, the new string will
        be shorter, but the space used is still proportional to the length of the
        output string, which can be up to N.
    """
    return inputString.replace(' ', '')

```
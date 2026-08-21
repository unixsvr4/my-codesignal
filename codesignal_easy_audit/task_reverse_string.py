"""
Solution for: reverseString
Task ID: reverse_string
"""

```python
def reverseString(inputString: str) -> str:
    """
    Reverses a given string.

    This function takes an input string and returns a new string with its
    characters in reverse order. It leverages Python's efficient string slicing
    mechanism for a concise and optimized solution.

    Args:
        inputString: The string to be reversed.

    Returns:
        A new string with the characters of inputString in reverse order.

    Time Complexity:
        O(N), where N is the length of `inputString`. Creating a new string
        from a slice requires iterating through all characters of the original string.

    Space Complexity:
        O(N), where N is the length of `inputString`. A new string of length N
        is created to store the reversed characters.
    """
    return inputString[::-1]

```
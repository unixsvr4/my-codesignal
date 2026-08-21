"""
Solution for: different_symbols_naive
"""

```python
def differentSymbolsNaive(s: str) -> int:
    """
    Given a string, find the number of different characters in it.

    This function counts the number of unique characters present in the input string `s`.
    It leverages Python's built-in set data structure, which stores only unique elements.
    By converting the string to a set, duplicate characters are automatically removed,
    and the length of the resulting set gives the count of distinct characters.

    Args:
        s: A string consisting of lowercase English letters.
           Constraints: 1 <= s.length <= 1000.

    Returns:
        An integer, the number of distinct characters in s.

    Time Complexity:
        O(N), where N is the length of the input string `s`.
        Creating a set from an iterable (string) involves iterating through each character
        once. On average, adding an element to a set takes O(1) time.

    Space Complexity:
        O(1), as the maximum number of distinct characters is bounded by the size of
        the alphabet (26 for lowercase English letters), regardless of the input string's
        length. The space used by the set will not exceed 26 elements.
    """
    return len(set(s))

```
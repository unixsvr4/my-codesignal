"""
Solution for: all_longest_strings
"""

```python
def allLongestStrings(inputArray: list[str]) -> list[str]:
    """
    Given an array of strings, returns another array containing all of its longest strings.

    The function operates in two conceptual passes:
    1. It first determines the maximum length among all strings in the `inputArray`.
    2. It then iterates through the `inputArray` again, collecting all strings
       whose length matches the previously found maximum length.

    Args:
        inputArray: A non-empty list of strings.
                    Constraints: 1 <= len(inputArray) <= 10,
                                 1 <= len(inputArray[i]) <= 10.

    Returns:
        A list of strings, where each string is one of the longest from `inputArray`.

    Examples:
        For inputArray = ["aba", "aa", "ad", "vcd", "aba"], the output is ["aba", "vcd", "aba"].
        For inputArray = ["a", "abc", "cbd", "zzzzzz", "a", "abcdef", "asasa", "aaaaaaa"], the output is ["aaaaaaa"].

    Time Complexity: O(L), where L is the total number of characters across all strings in `inputArray`.
                     This is because the solution effectively iterates through the input array twice,
                     and each string length calculation is proportional to the string's length.
                     Given the constraints (max 10 strings, max 10 chars each), L is at most 100.

    Space Complexity: O(L_longest), where L_longest is the total number of characters
                      in the longest strings returned. In the worst case, all strings
                      could be of the maximum length, making L_longest equal to L.
    """
    # Step 1: Find the maximum length among all strings in inputArray.
    # The `max()` function with `key=len` efficiently finds the string with the maximum length
    # in a single pass. We then take its length.
    max_length = len(max(inputArray, key=len))

    # Step 2: Collect all strings that have this maximum length.
    # This uses a list comprehension for a concise and Pythonic way to filter the strings.
    longest_strings = [s for s in inputArray if len(s) == max_length]

    return longest_strings
```
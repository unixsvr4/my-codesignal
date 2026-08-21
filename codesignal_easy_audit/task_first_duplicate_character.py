"""
Solution for: first_duplicate_character
"""

The task requires finding the first character in a given string that appears more than once. The definition of "first" here is crucial: it refers to the character whose *second* occurrence appears earliest in the string. If no character is duplicated, an empty string should be returned.

### Approach

We can solve this efficiently by iterating through the string once and keeping track of characters we have already encountered. A hash set (Python's `set`) is ideal for this purpose because it allows for O(1) average-case time complexity for adding elements and checking for membership.

1.  **Initialize a `seen_characters` set**: This set will store all unique characters encountered so far during our iteration.
2.  **Iterate through the `inputString`**: For each character `char` in the string:
    *   **Check if `char` is in `seen_characters`**:
        *   If `char` is already in the set, it means this is its second (or subsequent) occurrence. Since we are iterating from left to right, this is the *first* time we encounter a character that has already been seen. This character's second occurrence is at the current index, and this index is guaranteed to be the minimum among all second occurrences of any duplicated character. Therefore, we have found our answer, and we can immediately `return char`.
    *   **If `char` is not in `seen_characters`**:
        *   Add `char` to the `seen_characters` set. This marks it as a character we have now seen at least once.
3.  **Handle no duplicates**: If the loop completes without returning any character, it means no character was duplicated throughout the entire string. In this case, `return ""`.

This approach correctly identifies the character whose second occurrence appears earliest, as demonstrated by the provided examples.

### Python 3 Solution

```python
def firstDuplicateCharacter(inputString: str) -> str:
    """
    Finds the first character that appears more than once in a string.

    The "first" character is defined as the character whose second occurrence
    appears earliest in the string.

    Args:
        inputString: A non-empty string consisting of lowercase English letters.
                     Constraints: 1 <= inputString.length <= 10^5.

    Returns:
        The first duplicated character as a string, or an empty string if no
        character is duplicated.

    Examples:
        firstDuplicateCharacter("abacaba") == "a"
        firstDuplicateCharacter("abccba") == "c"
        firstDuplicateCharacter("abcde") == ""
    """
    seen_characters = set()

    for char in inputString:
        if char in seen_characters:
            # If the character is already in our set, it means we've seen it before.
            # Since we iterate from left to right, this is the first time we
            # encounter a character that has a duplicate, and this current
            # occurrence is its second. This character's second appearance
            # has the earliest index compared to any other duplicated character.
            return char
        else:
            # If the character is not in our set, add it to mark that we've seen it.
            seen_characters.add(char)

    # If the loop finishes, it means no character was duplicated in the string.
    return ""

```

### Complexity Analysis

*   **Time Complexity: O(N)**
    Where N is the length of the `inputString`. We iterate through the string exactly once. Each operation within the loop (checking for membership `char in seen_characters` and adding to the set `seen_characters.add(char)`) takes O(1) time on average for hash sets. Therefore, the total time complexity is linear with respect to the input string's length.

*   **Space Complexity: O(1)**
    The `seen_characters` set stores unique characters encountered. Since the input string consists only of lowercase English letters, the maximum number of unique characters is 26. This means the size of the set will never exceed 26 elements, regardless of the input string's length. As 26 is a constant, the space complexity is considered constant, O(1).
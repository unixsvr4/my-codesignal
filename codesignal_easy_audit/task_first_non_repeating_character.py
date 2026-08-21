"""
Solution for: first_non_repeating_character
"""

The task requires finding the 0-indexed position of the first character in a given string `s` that appears only once. If no such character exists, -1 should be returned. The string `s` consists of lowercase English letters, and its length can be up to 10^5.

To solve this efficiently, we can use a two-pass approach with a hash map (Python dictionary) to store character frequencies.

**Algorithm:**

1.  **First Pass (Frequency Counting):**
    *   Initialize an empty dictionary, `char_counts`, to store the frequency of each character in the string `s`.
    *   Iterate through the input string `s` once. For each character encountered, increment its count in `char_counts`. If the character is not yet in the dictionary, add it with a count of 1.

2.  **Second Pass (Finding First Non-Repeating Character):**
    *   Iterate through the input string `s` *again*, this time keeping track of the character's original index using `enumerate`.
    *   For each character `char` at index `i`:
        *   Check its frequency in `char_counts`.
        *   If `char_counts[char]` is equal to 1, it means this character appears only once in the string. Since we are iterating through the string in order, this `char` is the *first* non-repeating character encountered. Return its index `i`.

3.  **No Non-Repeating Character:**
    *   If the second loop completes without finding any character with a count of 1, it means all characters in the string repeat. In this case, return -1.

**Example Walkthrough (`s = "loveleetcode"`):**

1.  **First Pass:**
    *   `char_counts` will be populated:
        *   `l`: 2
        *   `o`: 2
        *   `v`: 1
        *   `e`: 3
        *   `t`: 1
        *   `c`: 1
        *   `d`: 1
    *   `char_counts = {'l': 2, 'o': 2, 'v': 1, 'e': 3, 't': 1, 'c': 1, 'd': 1}`

2.  **Second Pass:**
    *   `i = 0, char = 'l'`: `char_counts['l']` is 2 (not 1).
    *   `i = 1, char = 'o'`: `char_counts['o']` is 2 (not 1).
    *   `i = 2, char = 'v'`: `char_counts['v']` is 1. Return `2`.

This approach ensures that we find the *first* non-repeating character by preserving the original order during the second pass.

```python
class Solution:
    def firstNonRepeatingCharacter(self, s: str) -> int:
        """
        Finds the first non-repeating character in a string and returns its index.

        Args:
            s: The input string, consisting of lowercase English letters.

        Returns:
            The 0-indexed position of the first non-repeating character,
            or -1 if none exists.

        Time Complexity: O(N)
            The algorithm performs two passes over the input string `s`.
            The first pass iterates through the string to populate the character
            frequency dictionary, taking O(N) time. Dictionary operations (get, set)
            are O(1) on average.
            The second pass iterates through the string again to find the first
            character with a frequency of 1, also taking O(N) time. Dictionary
            lookups are O(1) on average.
            Therefore, the total time complexity is O(N) + O(N) = O(N), where N
            is the length of the string `s`.

        Space Complexity: O(1)
            The `char_counts` dictionary stores the frequency of unique characters.
            Since the input string `s` is constrained to consist only of lowercase
            English letters, there can be at most 26 unique characters.
            Thus, the maximum size of the dictionary is constant (26 entries),
            making the space complexity O(1) regardless of the length of `s`.
        """
        # Step 1: Count character frequencies
        # A dictionary to store character counts.
        # Keys are characters, values are their frequencies.
        char_counts = {}
        for char in s:
            char_counts[char] = char_counts.get(char, 0) + 1

        # Step 2: Iterate through the string to find the first character
        # with a count of 1.
        for i, char in enumerate(s):
            if char_counts[char] == 1:
                return i

        # If no non-repeating character is found after checking all characters
        return -1

```
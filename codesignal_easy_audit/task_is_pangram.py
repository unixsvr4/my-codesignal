"""
Solution for: is_pangram
"""

```python
def isPangram(sentence: str) -> bool:
    """
    Checks if a given sentence is a pangram.

    A pangram is a sentence or phrase that contains every letter of the alphabet at least once,
    ignoring case and non-alphabetic characters.

    Args:
        sentence: The input string to check.
                  Constraints: 1 <= sentence.length <= 10^3.

    Returns:
        True if the sentence is a pangram, False otherwise.

    Time Complexity: O(N), where N is the length of the input sentence.
                     Each character in the sentence is processed once.
                     Operations like `char.lower()`, `char.isalpha()`, and `set.add()`
                     take O(1) time on average. The early exit optimization can
                     terminate processing even faster if all 26 letters are found early.

    Space Complexity: O(1), as the `seen_letters` set stores at most 26 unique lowercase
                      English letters. This is a constant amount of space, independent
                      of the input sentence's length.
    """
    # A set is used to store unique alphabetic characters encountered.
    # Sets provide efficient O(1) average time complexity for adding elements
    # and checking their presence, and automatically handle uniqueness.
    seen_letters = set()

    # Iterate through each character in the input sentence.
    for char in sentence:
        # Convert the character to lowercase to ensure case-insensitivity.
        lower_char = char.lower()

        # Check if the character is an alphabetic character (a-z).
        # Non-alphabetic characters (numbers, spaces, punctuation) are ignored.
        if lower_char.isalpha():
            # Add the lowercase alphabetic character to the set.
            # If the character is already in the set, adding it again has no effect.
            seen_letters.add(lower_char)

            # Optimization: If we have already found all 26 unique letters of the
            # English alphabet, we can immediately return True without processing
            # the rest of the sentence.
            if len(seen_letters) == 26:
                return True

    # After iterating through the entire sentence, check if the total count of
    # unique alphabetic characters found is exactly 26.
    return len(seen_letters) == 26

```
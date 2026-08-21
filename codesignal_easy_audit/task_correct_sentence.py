"""
Solution for: correct_sentence
"""

```python
def correctSentence(sentence: str) -> str:
    """
    Corrects the capitalization and punctuation of a given sentence.

    Ensures that the first letter of the sentence is capitalized and the sentence
    ends with a single period ('.'). If the sentence already ends with a period,
    no additional period is added. If it ends with other punctuation ('!', '?'),
    it is replaced with a period.

    Args:
        sentence: A string representing a sentence.
                  Constraints: 1 <= sentence.length <= 100.

    Returns:
        The corrected sentence.

    Time Complexity: O(N), where N is the length of the input sentence.
                     String slicing and concatenation operations take time proportional
                     to the length of the string. Given N <= 100, this is highly efficient.
    Space Complexity: O(N), where N is the length of the input sentence.
                      New strings are created during intermediate steps (e.g., for
                      capitalization and punctuation adjustment), proportional to the
                      length of the original string.
    """
    # Step 1: Capitalize the first letter of the sentence.
    # We use sentence[0].upper() for the first character and sentence[1:] for the rest
    # to ensure only the first letter's case is changed, preserving the rest of the string.
    # This is preferred over .capitalize() which would lowercase all other characters.
    corrected_sentence = sentence[0].upper() + sentence[1:]

    # Step 2: Ensure the sentence ends with a single period.
    last_char = corrected_sentence[-1]

    if last_char in ('!', '?'):
        # If the sentence ends with '!' or '?', replace it with a period.
        final_sentence = corrected_sentence[:-1] + '.'
    elif last_char == '.':
        # If the sentence already ends with a period, no change is needed.
        final_sentence = corrected_sentence
    else:
        # If the sentence does not end with any punctuation, add a period.
        final_sentence = corrected_sentence + '.'

    return final_sentence

```
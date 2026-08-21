"""
Solution for: reverseWords
Task ID: reverse_words
"""

```python
def reverseWords(sentence: str) -> str:
    """
    Reverses the order of words in a given sentence.

    Words are separated by a single space. The input sentence is guaranteed to have
    no leading or trailing spaces, and words are separated by exactly one space.

    Args:
        sentence: The input string consisting of English letters and spaces.
                  Constraints: 1 <= sentence.length <= 100.

    Returns:
        The sentence with words in reverse order.

    Examples:
        reverseWords("hello world") == "world hello"
        reverseWords("the quick brown fox") == "fox brown quick the"

    Time Complexity: O(N), where N is the length of the input sentence.
                     Splitting the string into words takes O(N) time.
                     Reversing the list of words takes O(K) time, where K is the number of words (K <= N).
                     Joining the words back into a string takes O(N) time.
                     The dominant operations are linear with respect to the sentence length.

    Space Complexity: O(N), where N is the length of the input sentence.
                      Storing the list of words after splitting requires O(N) space
                      (total characters across all words).
                      The final result string also requires O(N) space.
    """
    # 1. Split the sentence into a list of words.
    # The `split(' ')` method is used to explicitly split by a single space,
    # which aligns with the problem's guarantee about word separation.
    words = sentence.split(' ')

    # 2. Reverse the order of the words in the list.
    # Slicing `[::-1]` creates a new list with the elements in reverse order.
    reversed_words = words[::-1]

    # 3. Join the reversed words back into a single string,
    # using a single space as the separator between words.
    return ' '.join(reversed_words)

```
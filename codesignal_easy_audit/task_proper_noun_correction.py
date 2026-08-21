"""
Solution for: proper_noun_correction
"""

```python
def solution(noun: str) -> str:
    """Corrects the capitalization of a proper noun.

    Ensures the first character is uppercase and all remaining characters
    are lowercase.

    Time Complexity: O(N) where N is the length of the string 'noun'.
    Space Complexity: O(N) required to construct and return the new string.

    :param noun: A string consisting of English letters only.
    :return: The corrected proper noun.
    """
    return noun.capitalize()
```
"""
Solution for: checkPalindrome
Task ID: check_palindrome
"""

```python
def checkPalindrome(inputString: str) -> bool:
    """
    Checks if the given string is a palindrome.

    A palindrome is a word, phrase, or sequence that reads the same
    backwards as forwards. This function uses a two-pointer approach
    for optimal space complexity.

    Args:
        inputString (str): The string to check.
                           Constraints: Non-empty, consists of lowercase English letters.
                           1 <= inputString.length <= 10^5.

    Returns:
        bool: True if inputString is a palindrome, False otherwise.

    Time Complexity:
        O(N), where N is the length of inputString.
        The function uses a two-pointer approach, iterating through at most half
        of the string's length. In each iteration, it performs constant time
        character comparisons and pointer movements.

    Space Complexity:
        O(1).
        The function uses a constant amount of extra space for two pointers
        (left and right indices), regardless of the input string's length.
    """
    left = 0
    right = len(inputString) - 1

    while left < right:
        # If characters at the current left and right pointers do not match,
        # the string is not a palindrome.
        if inputString[left] != inputString[right]:
            return False
        
        # Move pointers inward to check the next pair of characters.
        left += 1
        right -= 1
    
    # If the loop completes, it means all character pairs matched,
    # so the string is a palindrome.
    return True

```
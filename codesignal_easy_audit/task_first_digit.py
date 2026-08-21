"""
Solution for: first_digit
"""

```python
def firstDigit(inputString: str) -> str:
    """
    Finds the first digit that occurs in a given string.

    Iterates through the input string character by character and returns the
    first character encountered that is a digit. The input string is guaranteed
    to contain at least one digit.

    Args:
        inputString (str): The string to search within.
                           Constraints: '3 <= inputString.length <= 1000'
                           Guaranteed to contain at least one digit.

    Returns:
        str: The first digit found in the inputString.

    Time Complexity:
        O(N), where N is the length of `inputString`. In the worst case,
        the function might iterate through the entire string if the first
        digit is at the end. In the best case, it's O(1) if the first
        character is a digit.

    Space Complexity:
        O(1). The function uses a constant amount of extra space regardless
        of the input string's length.
    """
    for char in inputString:
        if char.isdigit():
            return char
    
    # This part of the code should theoretically be unreachable given the
    # problem constraint that 'inputString' is guaranteed to contain at least one digit.
    # However, for robustness in a real-world scenario, one might raise an error
    # or return a default value if the constraint were ever violated.
    # For this problem, we can assume the loop will always find and return a digit.
    return '' # Placeholder, should not be reached
```
"""
Solution for: even_digits_only
"""

```python
def evenDigitsOnly(n: int) -> bool:
    """
    Checks if all digits of a given integer 'n' are even.

    This function iterates through each digit of the input integer 'n' from right to left.
    It extracts the last digit using the modulo operator (%) and then removes it using
    integer division (//). If any extracted digit is found to be odd (i.e., its remainder
    when divided by 2 is not 0), the function immediately returns False. If the loop
    completes, it means all digits encountered were even, and the function returns True.

    Args:
        n: An integer within the range 1 <= n <= 10^9.

    Returns:
        True if all digits of 'n' are even, False otherwise.

    Time Complexity:
        O(log10(n)) - The number of operations is directly proportional to the number of
                      digits in 'n'. For each digit, a constant number of arithmetic
                      operations (modulo and integer division) are performed.
                      For n = 10^9, there are at most 10 digits, making this very efficient.

    Space Complexity:
        O(1) - The algorithm uses a fixed amount of auxiliary space, regardless of the
              magnitude of the input integer 'n'. Only a few variables are used to
              store the current number and the extracted digit.
    """
    while n > 0:
        digit = n % 10  # Get the last digit
        if digit % 2 != 0:  # Check if the digit is odd
            return False    # If odd, immediately return False
        n //= 10        # Remove the last digit
    return True         # If the loop completes, all digits were even
```
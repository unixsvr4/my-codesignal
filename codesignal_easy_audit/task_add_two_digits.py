"""
Solution for: addTwoDigits
Task ID: add_two_digits
"""

```python
def addTwoDigits(n: int) -> int:
    """
    Calculates the sum of the digits of a two-digit integer.

    Given a two-digit integer n, this function extracts its tens digit
    and units digit and returns their sum.

    Args:
        n: A two-digit integer, guaranteed to be within the range [10, 99].

    Returns:
        An integer representing the sum of the digits of n.

    Examples:
        addTwoDigits(29) == 11  (2 + 9)
        addTwoDigits(48) == 12  (4 + 8)

    Time Complexity: O(1)
        The function performs a fixed number of arithmetic operations
        (integer division, modulo, and addition) regardless of the input value n.
        These operations take constant time.

    Space Complexity: O(1)
        The function uses a constant amount of memory to store the input
        and a few intermediate variables (tens_digit, units_digit).
        No data structures are allocated that scale with the input size.
    """
    # Extract the tens digit using integer division
    tens_digit = n // 10

    # Extract the units digit using the modulo operator
    units_digit = n % 10

    # Return the sum of the two digits
    return tens_digit + units_digit

```
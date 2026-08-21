"""
Solution for: circleOfNumbers
Task ID: circle_of_numbers
"""

```python
def circleOfNumbers(n: int, firstNumber: int) -> int:
    """
    Finds the number diametrically opposite to firstNumber on a circle of numbers.

    The circle contains numbers from 0 to n-1 arranged in a clockwise manner.
    To find the diametrically opposite number, one needs to move n/2 positions
    around the circle from the `firstNumber`. The modulo operator ensures
    that the result wraps around correctly if the sum exceeds n-1.
    Since `n` is guaranteed to be even, `n // 2` (integer division) yields
    an exact integer representing half the circle's circumference in terms of positions.

    Args:
        n: The total number of elements in the circle.
           Constraints: 4 <= n <= 20, n is even.
        firstNumber: The starting number on the circle.
                     Constraints: 0 <= firstNumber <= n - 1.

    Returns:
        The integer representing the number diametrically opposite to `firstNumber`.

    Time Complexity: O(1)
        The solution involves a fixed number of basic arithmetic operations
        (addition, integer division, and modulo). These operations execute
        in constant time, regardless of the input values, as `n` is small.

    Space Complexity: O(1)
        The solution uses a constant amount of memory to store the input
        parameters and the single integer result. No data structures are
        created that scale with the input size.
    """
    # Calculate the number of positions to move to find the opposite point.
    # This is exactly half the total number of elements.
    half_circle_offset = n // 2

    # Add this offset to the firstNumber.
    # Use the modulo operator (%) with n to handle wrapping around the circle.
    # For example, if (firstNumber + half_circle_offset) is n or greater,
    # the modulo operation will bring it back into the 0 to n-1 range.
    opposite_number = (firstNumber + half_circle_offset) % n

    return opposite_number

```
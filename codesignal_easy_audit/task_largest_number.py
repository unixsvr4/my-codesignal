"""
Solution for: largestNumber
Task ID: largest_number
"""

```python
def largestNumber(n: int) -> int:
    """
    Given an integer n, return the largest number that contains exactly n digits.

    The largest n-digit number can be mathematically expressed as 10^n - 1.
    For example:
    - If n = 1, the largest 1-digit number is 10^1 - 1 = 9.
    - If n = 2, the largest 2-digit number is 10^2 - 1 = 99.
    - If n = 3, the largest 3-digit number is 10^3 - 1 = 999.

    Args:
        n: An integer representing the number of digits (1 <= n <= 7).

    Returns:
        An integer representing the largest n-digit number.

    Time Complexity: O(1)
        The calculation involves a fixed number of arithmetic operations (exponentiation
        and subtraction). For the given constraint 1 <= n <= 7, this is a constant-time
        operation, as the numbers involved are small and fit within standard integer
        representations.

    Space Complexity: O(1)
        Only a constant amount of memory is used to store the input `n` and the
        resulting integer.
    """
    return (10 ** n) - 1

```
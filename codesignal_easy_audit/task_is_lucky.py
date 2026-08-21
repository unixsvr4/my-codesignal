"""
Solution for: isLucky
Task ID: is_lucky
"""

```python
def isLucky(n: int) -> bool:
    """
    Determines if a ticket number is lucky.

    A ticket number is considered lucky if the sum of the first half of its digits
    is equal to the sum of the second half.

    Args:
        n: An integer representing the ticket number.
           Constraints: 10 <= n <= 10^6, n has an even number of digits.

    Returns:
        True if the ticket number is lucky, False otherwise.

    Time Complexity:
        O(D), where D is the number of digits in n.
        1. Converting the integer `n` to a string `s` takes O(D) time.
        2. Slicing the string `s` into `s[:mid]` and `s[mid:]` takes O(D) time in total
           (as new string objects are created, each of length D/2).
        3. Summing the digits for each half using generator expressions iterates
           through D/2 characters for each half, performing constant time operations
           (int conversion and addition) for each, resulting in O(D) total operations.
        Given D is very small (maximum 6 for n <= 10^6), this is highly efficient.

    Space Complexity:
        O(D), where D is the number of digits in n.
        1. Storing the string representation `s` of `n` requires O(D) space.
        2. The string slices `s[:mid]` and `s[mid:]` also temporarily consume O(D) space.
    """
    s = str(n)
    length = len(s)
    
    # The problem guarantees n has an even number of digits,
    # so length will always be even.
    mid = length // 2
    
    # Calculate the sum of digits for the first half of the ticket number
    first_half_sum = sum(int(digit) for digit in s[:mid])
    
    # Calculate the sum of digits for the second half of the ticket number
    second_half_sum = sum(int(digit) for digit in s[mid:])
    
    # Return True if the sums are equal, False otherwise
    return first_half_sum == second_half_sum

```
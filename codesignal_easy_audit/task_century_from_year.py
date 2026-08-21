"""
Solution for: centuryFromYear
Task ID: century_from_year
"""

```python
def centuryFromYear(year: int) -> int:
    """
    Calculates the century a given year falls into.

    The first century spans from year 1 up to and including year 100,
    the second from year 101 up to and including year 200, and so on.

    Args:
        year: An integer representing the year (1 <= year <= 2005).

    Returns:
        An integer representing the century.

    Examples:
        centuryFromYear(1905) == 20  # 1905 is in the 20th century
        centuryFromYear(1700) == 17  # 1700 is in the 17th century
        centuryFromYear(1) == 1      # Year 1 is in the 1st century
        centuryFromYear(100) == 1    # Year 100 is in the 1st century
        centuryFromYear(101) == 2    # Year 101 is in the 2nd century
        centuryFromYear(2005) == 21  # Year 2005 is in the 21st century

    Time Complexity: O(1)
        The function performs a fixed number of arithmetic operations (subtraction,
        integer division, addition), which take constant time regardless of the
        magnitude of the input `year`.

    Space Complexity: O(1)
        The function uses a fixed amount of memory to store the input `year`
        and the result, without allocating any data structures that grow with
        the input size.
    """
    # This formula effectively implements a ceiling division using integer arithmetic.
    #
    # For years that are exact multiples of 100 (e.g., 1700):
    # (1700 - 1) // 100 + 1 = 1699 // 100 + 1 = 16 + 1 = 17.
    #
    # For years that are not exact multiples of 100 (e.g., 1905):
    # (1905 - 1) // 100 + 1 = 1904 // 100 + 1 = 19 + 1 = 20.
    #
    # This approach avoids floating-point arithmetic and external libraries
    # while being concise and efficient.
    return (year - 1) // 100 + 1

```
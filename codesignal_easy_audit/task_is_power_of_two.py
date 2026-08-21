"""
Solution for: is_power_of_two
"""

```python
def isPowerOfTwo(n: int) -> bool:
    """
    Determines if a given integer n is a power of two.

    Time Complexity: O(1) - Bitwise operations perform in constant time.
    Space Complexity: O(1) - Requires constant extra space.
    """
    return n > 0 and (n & (n - 1)) == 0
```
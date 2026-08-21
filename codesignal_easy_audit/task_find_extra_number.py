"""
Solution for: extraNumber
Task ID: find_extra_number
"""

```python
def extraNumber(a: int, b: int, c: int) -> int:
    """
    Given three integers a, b, and c, where exactly two of them are equal,
    return the value of the third (unique) integer.

    This solution leverages the properties of the XOR bitwise operator:
    - x ^ x = 0
    - x ^ 0 = x
    - XOR is associative and commutative.

    If we XOR all three numbers (a ^ b ^ c):
    - If a == b, then (a ^ a) ^ c = 0 ^ c = c.
    - If a == c, then (a ^ c) ^ b = 0 ^ b = b.
    - If b == c, then a ^ (b ^ c) = a ^ 0 = a.
    In all cases, the unique number is returned.

    Args:
        a (int): The first integer.
        b (int): The second integer.
        c (int): The third integer.

    Returns:
        int: The unique integer among a, b, and c.

    Complexity:
        Time: O(1) - The XOR operation on integers is a constant time operation.
        Space: O(1) - No additional data structures are used; only a few variables for input.
    """
    return a ^ b ^ c

```
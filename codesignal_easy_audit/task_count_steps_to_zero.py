"""
Solution for: count_steps_to_zero
"""

```python
def countStepsToZero(num: int) -> int:
    """
    Calculates the number of steps required to reduce a non-negative integer to zero.

    The rules for reduction are:
    1. If the current number is even, divide it by 2.
    2. If the current number is odd, subtract 1 from it.

    Args:
        num: A non-negative integer (0 <= num <= 10^6).

    Returns:
        The total number of steps to reach zero.

    Time Complexity: O(log num)
        In each step, the value of `num` is significantly reduced.
        If `num` is even, it's divided by 2, which is equivalent to a right bit shift.
        If `num` is odd, 1 is subtracted, making it even, which will then be divided by 2
        in a subsequent step (or immediately if the loop continues).
        Effectively, each pair of operations (subtract 1, then divide by 2) or single
        operation (divide by 2) reduces the magnitude of `num` by roughly half or
        processes one bit. Therefore, the number of steps is proportional to the
        number of bits in `num`, which is logarithmic with respect to `num`.
        For `num = 0`, the loop does not execute, resulting in O(1) steps.

    Space Complexity: O(1)
        The function uses a fixed, constant amount of memory for variables (`num`, `steps`)
        regardless of the input integer's magnitude.
    """
    steps = 0
    while num > 0:
        if num % 2 == 0:  # If num is even
            num //= 2
        else:  # If num is odd
            num -= 1
        steps += 1
    return steps

```
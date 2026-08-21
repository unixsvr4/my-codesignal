"""
Solution for: maxMultiple
Task ID: max_multiple
"""

The task requires finding the largest integer `N` that is a multiple of `divisor`, is less than or equal to `bound`, and is greater than 0.

Given the constraints:
- `2 <= divisor <= 10`
- `5 <= bound <= 100`
- It is guaranteed that such a number exists.

We are looking for `N` such that:
1. `N = k * divisor` for some positive integer `k`.
2. `N <= bound`

Combining these, we get `k * divisor <= bound`.
To find the largest `N`, we need to find the largest possible integer `k`.
From `k * divisor <= bound`, we can deduce `k <= bound / divisor`.
Since `k` must be an integer, the largest possible `k` is `floor(bound / divisor)`.

Let `k_max = floor(bound / divisor)`.
Then the largest integer `N` satisfying all conditions is `k_max * divisor`.

In Python, integer division `//` performs floor division for positive numbers, so `bound // divisor` directly gives `floor(bound / divisor)`.

Therefore, the solution is `(bound // divisor) * divisor`.

Example 1: `divisor = 3`, `bound = 10`
`k_max = floor(10 / 3) = 3`
`N = 3 * 3 = 9`

Example 2: `divisor = 7`, `bound = 23`
`k_max = floor(23 / 7) = 3`
`N = 3 * 7 = 21`

This approach directly calculates the result using basic arithmetic operations, making it highly efficient.

```python
def maxMultiple(divisor: int, bound: int) -> int:
    """
    Finds the largest integer N such that N is divisible by divisor,
    N is less than or equal to bound, and N is greater than 0.

    It is guaranteed that such a number exists.

    Args:
        divisor (int): The divisor (2 <= divisor <= 10).
        bound (int): The upper bound (5 <= bound <= 100).

    Returns:
        int: The largest multiple of divisor that is less than or equal to bound.

    Time complexity: O(1)
        The solution involves a fixed number of arithmetic operations (integer division and multiplication),
        which take constant time regardless of the input values within the given constraints.

    Space complexity: O(1)
        The solution uses a constant amount of memory for variables, independent of the input size.
    """
    # Calculate the largest integer k such that k * divisor <= bound.
    # This is achieved by integer division: bound // divisor.
    # Then, multiply k by divisor to get the desired N.
    return (bound // divisor) * divisor

```
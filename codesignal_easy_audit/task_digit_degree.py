"""
Solution for: digitDegree
Task ID: digit_degree
"""

The task requires calculating the "digit degree" of an integer `n`. The digit degree is defined as the number of times we need to replace an integer with the sum of its digits until we obtain a one-digit integer.

**Algorithm:**

1.  **Base Case:** If the input integer `n` is already a one-digit number (i.e., `n < 10`), its digit degree is `0`.
2.  **Iterative Calculation:**
    *   Initialize a `degree` counter to `0`.
    *   Use a `while` loop that continues as long as `n` is not a one-digit number (`n >= 10`).
    *   Inside the loop:
        *   Increment the `degree` counter.
        *   Calculate the sum of the digits of the current `n`. This can be done by converting `n` to a string, iterating through its characters, converting each character back to an integer, and summing them up.
        *   Update `n` to this newly calculated sum of digits.
    *   Once the loop terminates (meaning `n` has become a one-digit number), return the final `degree`.

**Example Walkthrough (n = 91):**

1.  `n = 91`. `degree = 0`.
2.  `91 >= 10` is true.
    *   `degree` becomes `1`.
    *   Sum of digits for `91`: `9 + 1 = 10`.
    *   `n` becomes `10`.
3.  `10 >= 10` is true.
    *   `degree` becomes `2`.
    *   Sum of digits for `10`: `1 + 0 = 1`.
    *   `n` becomes `1`.
4.  `1 >= 10` is false. The loop terminates.
5.  Return `degree = 2`.

This approach directly implements the definition of digit degree. The number `n` rapidly decreases in value with each step (e.g., `999,999,999` becomes `81` in one step), ensuring the loop runs a very small, constant number of times for the given constraints.

```python
def digitDegree(n: int) -> int:
    """
    Calculates the digit degree of an integer n.

    The digit degree is the number of times we need to replace the integer
    with the sum of its digits until we get a one-digit integer.

    Args:
        n: An integer (5 <= n <= 10^9).

    Returns:
        The digit degree of n.
    """
    # If n is already a one-digit number, its degree is 0.
    if n < 10:
        return 0

    degree = 0
    current_n = n

    # Continue replacing n with the sum of its digits until it becomes a one-digit number.
    while current_n >= 10:
        degree += 1
        
        # Calculate the sum of digits for current_n
        # Convert the number to a string, then sum its integer digits.
        current_n = sum(int(digit) for digit in str(current_n))
        
    return degree

```
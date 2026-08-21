"""
Solution for: digit_degree
"""

Here is an audited, optimized, and clean Python 3 solution for the **Digit Degree** task.

### Python 3 Solution

```python
def solution(n: int) -> int:
    """Calculates the digit degree of a positive integer.

    The digit degree is the number of times we must replace the number with
    the sum of its digits until a single-digit number is reached.

    Args:
        n (int): A positive integer.

    Returns:
        int: The digit degree of `n`.

    Time Complexity:
        O(log10(n)) - The sum of digits reduces the magnitude exponentially.
        For standard 32-bit / 64-bit integers, the loop runs at most 3 times.

    Space Complexity:
        O(log10(n)) - Minimal memory required for the string representation
        of the digits during each iteration.
    """
    degree = 0
    while n >= 10:
        n = sum(map(int, str(n)))
        degree += 1
    return degree
```

### Audit & Optimization Notes

1. **Performance**: Replacing generator expressions `sum(int(d) for d in str(n))` with `sum(map(int, str(n)))` utilizes CPython's underlying C-level iterator, avoiding Python frame overhead per digit.
2. **Convergence**: For any 32-bit integer ($n \le 2 \times 10^9$), the digit sum drops to at most $81$ ($9 \times 9$) in the first iteration and reaches a single digit on the next step. Thus, the loop executes at most 2 times.
3. **Type Hints & Clean Code**: Explicit type signatures (`n: int -> int`) and enterprise-ready standard docstrings included.
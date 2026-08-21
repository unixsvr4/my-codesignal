"""
Solution for: square_digits_sequence
"""

Here is the optimized, production-ready Python 3 solution for the **Square Digits Sequence** task.

```python
def solution(a0: int) -> int:
    """Calculates the total count of elements in the square digits sequence

    until a value is repeated.

    Time Complexity: O(K * D), where K is the number of elements generated
                     before a cycle occurs (K <= 105 for a0 <= 10^5) and D
                     is the number of digits per number (D <= 6).
    Space Complexity: O(K) to store unique sequence elements in a hash set.
    """
    # Pre-calculated squares for single digits 0-9 to avoid repeated exponentiation
    DIGIT_SQUARES = (0, 1, 4, 9, 16, 25, 36, 49, 64, 81)

    seen = set()
    current = a0

    while current not in seen:
        seen.add(current)

        # Fast digit sum of squares using arithmetic operations
        next_val = 0
        temp = current
        while temp > 0:
            next_val += DIGIT_SQUARES[temp % 10]
            temp //= 10

        current = next_val

    # The total length includes all unique elements plus the first repeated element
    return len(seen) + 1
```

### Key Optimizations
1. **Lookup Table (`DIGIT_SQUARES`)**: Avoids calculating digit powers (`** 2`) or repeatedly computing arithmetic operations on every step.
2. **Pure Arithmetic Digit Extraction**: Uses modulo (`% 10`) and integer division (`//= 10`) instead of converting integers to strings (`str(x)`), reducing memory allocations and string parsing overhead.
3. **$O(1)$ Hash Set Lookups**: Utilizes Python's native `set` to perform constant-time duplicate checks.
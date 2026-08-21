"""
Solution for: digit_sum_inverse
"""

Here is the optimized, clean Python 3 solution for the **Digit Sum Inverse** task.

### Solution

```python
from math import comb

def solution(sum_: int, numberOfDigits: int) -> int:
    """
    Calculates the count of `numberOfDigits`-digit positive integers (without leading zeros)
    whose digits sum to `sum_`.

    Time Complexity: O(numberOfDigits)
    Space Complexity: O(1)
    """
    # Validation for impossible digit sums
    if numberOfDigits < 1 or sum_ < 1 or sum_ > 9 * numberOfDigits:
        return 0

    def count_with_leading_zeros(s: int, d: int) -> int:
        """Counts d-digit tuples (0-9) summing to s using Stars & Bars with Inclusion-Exclusion."""
        if d == 0:
            return 1 if s == 0 else 0
        
        total = 0
        for i in range(d + 1):
            rem = s - 10 * i
            if rem < 0:
                break
            ways = comb(d, i) * comb(rem + d - 1, d - 1)
            total += ways if i % 2 == 0 else -ways
            
        return total

    # Total valid d-digit combinations minus combinations with leading zero (d-1 digits)
    return count_with_leading_zeros(sum_, numberOfDigits) - count_with_leading_zeros(sum_, numberOfDigits - 1)
```

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(\text{numberOfDigits})$. The loop runs at most $\lfloor \frac{\text{sum\_}}{10} \rfloor + 1 \le \text{numberOfDigits} + 1$ times. `math.comb` executes in linear time relative to `numberOfDigits` with Python's C-optimized big-integer arithmetic.
- **Space Complexity:** $\mathcal{O}(1)$ auxiliary space, as calculations are performed using scalar variables.
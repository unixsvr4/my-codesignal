"""
Solution for: digits_product
"""

### Code Review & Audit Summary

1. **Algorithm Correctness**: The greedy strategy (dividing by single-digit factors from `9` down to `2`) is optimal. It minimizes the total number of digits first, and places smaller digits in higher positional values to yield the smallest possible integer.
2. **Edge Cases**:
   - `product == 0`: Correctly handled; returns `10` (since `1 * 0 = 0` and `10` is the smallest positive integer with digit product `0`).
   - `1 <= product < 10`: Correctly returns `product` itself.
   - Non-factorable numbers (e.g., primes $\ge 11$): Correctly returns `-1`.
3. **Optimization Opportunity**: The original string concatenation (`''.join(...)`) and `reversed()` list operations introduce unnecessary memory allocations. We can build the integer result directly via arithmetic operations, reducing space complexity to $O(1)$ aux space.

---

### Optimized Python 3 Solution

```python
def solution(product: int) -> int:
    """Finds the smallest positive integer whose digits multiply to the given product.

    Time Complexity: O(log(product)) - The outer loop runs a constant 8 times (digits 9 to 2),
                     and the inner loop divides the product by at least 2 on each step.
    Space Complexity: O(1) - Performs digit construction arithmetically using constant space.

    :param product: A non-negative integer representing the target digit product.
    :return: The smallest positive integer matching the product, or -1 if none exists.
    """
    if product == 0:
        return 10
    if product < 10:
        return product

    result = 0
    multiplier = 1

    # Greedily extract the largest single-digit factors first
    for digit in range(9, 1, -1):
        while product % digit == 0:
            result += digit * multiplier
            multiplier *= 10
            product //= digit

    # If product couldn't be reduced to 1, it has prime factors >= 11
    return result if product == 1 else -1
```
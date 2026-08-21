"""
Solution for: comfortable_numbers
"""

An optimized and clean Python 3 solution for the **Comfortable Numbers** task.

### Solution

```python
def solution(l: int, r: int) -> int:
    """Calculates the number of comfortable pairs (a, b) such that l <= a < b <= r.

    Time Complexity: O(r + (r - l + 1) * D), where D is the maximum digit sum
                     in the range [l, r] (D <= 27 for numbers up to 1000).
    Space Complexity: O(r) to store digit sums up to r.
    """
    # Precompute digit sums for all numbers up to r using dynamic programming
    digit_sums = [0] * (r + 1)
    for i in range(1, r + 1):
        digit_sums[i] = digit_sums[i // 10] + i % 10

    comfortable_pairs = 0

    # Iterate through all valid 'a' values
    for a in range(l, r):
        s_a = digit_sums[a]
        # 'b' can be at most 'a + s_a' because 'b - a <= s_a' is required
        max_b = min(r, a + s_a)

        for b in range(a + 1, max_b + 1):
            # Check the second condition: 'b - a <= s_b'
            if b - a <= digit_sums[b]:
                comfortable_pairs += 1

    return comfortable_pairs
```

### Key Improvements
1. **Digit Sum Precomputation**: Digit sums are calculated in $O(r)$ time using dynamic programming (`digit_sums[i] = digit_sums[i // 10] + i % 10`) rather than repeatedly converting numbers to strings via `str(x)`.
2. **Inner Loop Pruning**: Since $a$ and $b$ must satisfy $b - a \le s(a)$, the inner loop for $b$ only runs up to $\min(r, a + s(a))$ instead of scanning all the way to $r$.
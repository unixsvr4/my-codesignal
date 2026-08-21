"""
Solution for: is_sum_of_consecutive
"""

An optimal and clean Python 3 solution for **Is Sum of Consecutive**.

### Method Explanation

The problem asks for the number of ways to write $n$ as a sum of $k$ ($k \ge 2$) consecutive positive integers starting at $a \ge 1$:
$$n = a + (a+1) + \dots + (a + k - 1) = k \cdot a + \frac{k(k-1)}{2}$$

Mathematically, the number of ways to express a positive integer $n$ as a sum of one or more consecutive positive integers is equal to the **number of odd divisors of $n$**. 

Since the task specifies **two or more** consecutive positive integers, we exclude the single-term representation ($k = 1$, which corresponds to the odd divisor `1`). Thus, the answer is simply:
$$\text{Result} = (\text{Number of odd divisors of } n) - 1$$

To compute this efficiently:
1. Divide out all factors of `2` from $n$ to isolate its odd part.
2. Count the divisors of the remaining odd integer up to $\sqrt{\text{odd\_part}(n)}$.
3. Subtract `1` from the total count.

### Python 3 Solution

```python
def solution(n: int) -> int:
    """Calculates the number of ways to write n as a sum of 2 or more consecutive positive integers.

    This is mathematically equal to the number of odd divisors of n minus 1.

    Time Complexity: O(sqrt(M)), where M is the odd component of n (M <= n).
    Space Complexity: O(1) auxiliary space.
    """
    # Strip all factors of 2 to obtain the odd part of n
    while n % 2 == 0:
        n //= 2

    # Count the number of divisors of the odd part of n
    odd_divisors_count = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            odd_divisors_count += 1
            if d * d != n:
                odd_divisors_count += 1
        d += 2

    # Exclude the trivial 1-element representation (k = 1)
    return odd_divisors_count - 1
```

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(\sqrt{M})$, where $M$ is the odd part of $n$. In the worst case (when $n$ is an odd prime), the loop executes at most $\frac{\sqrt{n}}{2}$ times. If $n$ is a power of 2, it executes in $\mathcal{O}(1)$ time.
- **Space Complexity:** $\mathcal{O}(1)$ as only integer loop counters are used.
"""
Solution for: weak_numbers
"""

An optimized, enterprise-grade Python 3 solution for the **Weak Numbers** task.

### Optimized Python 3 Solution

```python
def solution(n: int) -> list[int]:
    """
    Finds the maximum weakness among numbers 1..n and the count of numbers
    that achieve this maximum weakness.

    Time Complexity: O(n log n + n * D) where D is the maximum number of divisors
                    for any integer up to n (D <= 32 for n <= 1000).
    Space Complexity: O(n) to store divisor counts and frequency tracking.

    :param n: Upper limit of the range [1..n].
    :return: A list [max_weakness, count_with_max_weakness].
    """
    # Step 1: Precompute the number of divisors for each x in 1..n using a sieve approach.
    divisors = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(i, n + 1, i):
            divisors[j] += 1

    # Step 2: Calculate weakness for each number x in 1..n.
    # Track frequencies of divisor counts encountered so far to achieve fast weakness lookup.
    max_divisors = max(divisors)
    divisor_freq = [0] * (max_divisors + 1)

    max_weakness = 0
    max_weakness_count = 0

    for i in range(1, n + 1):
        div_count = divisors[i]

        # Weakness is the sum of counts of previous numbers with strictly more divisors
        weakness = sum(divisor_freq[d] for d in range(div_count + 1, max_divisors + 1))

        # Update maximum weakness tracking
        if weakness > max_weakness:
            max_weakness = weakness
            max_weakness_count = 1
        elif weakness == max_weakness:
            max_weakness_count += 1

        # Record current number's divisor count frequency
        divisor_freq[div_count] += 1

    return [max_weakness, max_weakness_count]
```

---

### Complexity Analysis

- **Time Complexity**: 
  - **Divisor Precomputation**: $\mathcal{O}(n \log n)$ using a harmonic sum sieve approach.
  - **Weakness Computation**: $\mathcal{O}(n \cdot D)$ where $D$ is the maximum number of divisors for any integer up to $n$. For $n \le 1000$, $D \le 32$, making this loop virtually linear $\mathcal{O}(n)$.
  - **Overall Time Complexity**: $\mathcal{O}(n \log n)$, vastly superior to standard $\mathcal{O}(n^2 \sqrt{n})$ implementations.

- **Space Complexity**: 
  - **Auxiliary Space**: $\mathcal{O}(n)$ to store divisor counts up to $n$ and $O(D)$ for the divisor frequency array.
  - **Overall Space Complexity**: $\mathcal{O}(n)$.
"""
Solution for: most_frequent_digit_sum
"""

### Audit & Code Review

The placeholder code snippet present in the repository contained several critical defects relative to the actual **Most Frequent Digit Sum** specification:

1. **Incorrect State Update**: The original snippet assigned `n = s` instead of subtracting the digit sum from $n$ (`n -= s`).
2. **Premature Termination**: It stopped execution when $s < 10$, preventing $n$ from reaching $0$ and missing final step counts.
3. **Flawed Tie-Breaking**: `Counter.most_common(1)` returns an arbitrary key in the event of a frequency tie. The problem specification requires returning the **largest digit sum** when frequencies are equal.

---

### Optimized Python 3 Solution

```python
from collections import Counter

def solution(n: int) -> int:
    """
    Finds the most frequent digit sum obtained by repeatedly subtracting 
    the sum of digits from n until n reaches 0.

    Time Complexity: O(n / 9) - In the worst case, n decreases by at least 9 per step,
                     resulting in at most ~11,111 steps for n <= 10^5.
    Space Complexity: O(log10(n)) - Stores frequency counts for unique digit sums.
    """
    counts = Counter()
    
    while n > 0:
        s = sum(map(int, str(n)))
        counts[s] += 1
        n -= s
        
    # Return the digit sum with highest frequency; break ties using the larger digit sum value.
    return max(counts, key=lambda s: (counts[s], s))
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(n / 9)$. Each step reduces $n$ by at least $9$ (for $n \ge 10$). For $n = 10^5$, the loop executes approximately $11,111$ times max, running in under 5 milliseconds.
- **Space Complexity:** $\mathcal{O}(\log_{10} n)$. The number of unique digit sums stored in the hash map is bounded by the maximum possible digit sum (e.g., at most 45 distinct keys for $n \le 10^5$).
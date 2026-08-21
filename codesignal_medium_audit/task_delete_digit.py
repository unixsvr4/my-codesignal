"""
Solution for: delete_digit
"""

Here is the optimized Python 3 solution for the **Delete Digit** task.

### Optimized Implementation

```python
def solution(n: int) -> int:
    """Finds the largest integer resulting from deleting exactly one digit from n.

    Time Complexity: O(L) where L is the number of digits in n (at most 10 for standard integers).
    Space Complexity: O(L) to store the string representation of n and the resulting slice.
    """
    s = str(n)

    # Find the first digit that is smaller than the digit following it
    for i in range(len(s) - 1):
        if s[i] < s[i + 1]:
            return int(s[:i] + s[i + 1 :])

    # If all digits are in non-increasing order (e.g., 9876 or 222), remove the last digit
    return int(s[:-1])
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(L)$, where $L$ is the number of digits in `n`. 
  - Instead of generating and evaluating $L$ substrings of length $L - 1$ ($\mathcal{O}(L^2)$ time), this greedy approach finds the optimal digit to remove in a single linear scan ($\mathcal{O}(L)$ time).
- **Space Complexity:** $\mathcal{O}(L)$ to hold the string representation and slice.

---

### Key Optimizations & Correctness
1. **Greedy Strategy**: To maximize the resulting number, we want the most significant digit that differs to be as large as possible. Deleting the first digit $s[i]$ that is strictly less than its neighbor $s[i+1]$ places $s[i+1]$ (a larger digit) at index $i$, guaranteeing the largest possible value.
2. **Fallthrough Case**: If no digit is smaller than the next (i.e., digits are non-increasing like `9876` or equal like `222`), deleting the last digit retains the highest most-significant digits.
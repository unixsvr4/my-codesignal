"""
Solution for: delete_digit__already_shown_earlier___improved_version_kept_for_reference_
"""

Here is the optimized, audit-ready Python 3 solution for the **Delete Digit** task.

### Optimized Python 3 Solution

```python
def solution(n: int) -> int:
    """Calculates the maximum integer obtainable by deleting exactly one digit from n.

    Time Complexity: O(d), where d is the number of digits in n.
    Space Complexity: O(d), required for storing the string representation of n.

    Args:
        n (int): The input integer (n >= 10).

    Returns:
        int: The maximum integer possible after removing one digit.
    """
    s = str(n)

    # Find the first digit that is smaller than the next digit from the left.
    # Removing this digit replaces it with a larger digit at the highest possible significance.
    for i in range(len(s) - 1):
        if s[i] < s[i + 1]:
            return int(s[:i] + s[i + 1 :])

    # If all digits are in non-increasing order (e.g., 98765 or 2221),
    # removing the last digit yields the maximum possible value.
    return int(s[:-1])
```

### Key Improvements over the Reference Code:
1. **Time Complexity Optimization**: 
   - **Reference Solution**: $O(d^2)$ — generates $d$ substrings of length $d-1$ and parses each to an integer.
   - **Optimized Solution**: $O(d)$ — performs a single linear scan ($O(d)$) to greedily locate the target digit to delete, performing string slice/concatenation only once.
2. **Greedy Choice Property**:
   - To maximize the resulting number, we want to replace a digit with a larger one at the most significant (leftmost) position possible.
   - If no digit is smaller than its successor (i.e., digits are monotonically decreasing), removing the least significant (last) digit minimizes the reduction.
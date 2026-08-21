"""
Solution for: digit_sum_max
"""

### Audit Summary & Technical Feedback

The initial implementation has two main performance bottlenecks:
1. **Unnecessary Space Overhead:** Storing all elements in lists grouped by digit sum requires $O(N)$ memory for all array elements.
2. **Suboptimal Time Complexity:** Sorting each bucket of elements results in an overall time complexity of $O(N \log N)$ in the worst case (e.g., when all elements share the same digit sum).

#### Optimization Strategy
We can solve this problem in **$O(N)$ time** and **$O(U)$ space** (where $U$ is the number of unique digit sums, $U \le 162$ for standard 64-bit integers) using a single-pass hash map strategy:
- Maintain a hash map storing only the **maximum single value** seen so far for each digit sum.
- As we iterate through the array, if the current number's digit sum is already in the map, we calculate `current_num + max_seen_for_digit_sum` and update our global `max_sum`.
- Update the hash map with the maximum between the stored value and the current number.

---

### Optimized Python 3 Solution

```python
def solution(a: list[int]) -> int:
    """Calculates the maximum sum of two numbers with equal digit sums.

    Time Complexity: O(N * D), where N is the length of array `a` and D is the
                     maximum number of digits in an element (effectively O(N)
                     for standard integer types).
    Space Complexity: O(U), where U is the maximum number of unique digit sums
                      (bounded by 9 * max_digits, effectively O(1) space).
    """
    max_num_by_digit_sum = {}
    max_pair_sum = -1

    for num in a:
        # Fast digit sum calculation using string conversion
        digit_sum = sum(map(int, str(num)))

        if digit_sum in max_num_by_digit_sum:
            # Candidate pair found: current element + largest previous element
            max_pair_sum = max(max_pair_sum, num + max_num_by_digit_sum[digit_sum])
            # Keep the larger of the two values for future pairings
            if num > max_num_by_digit_sum[digit_sum]:
                max_num_by_digit_sum[digit_sum] = num
        else:
            max_num_by_digit_sum[digit_sum] = num

    return max_pair_sum
```
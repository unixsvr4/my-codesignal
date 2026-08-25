"""
Solution for: maximum_students_taking_exam
"""

An optimal Python 3 solution to solve the **Maximum Students Taking Exam** problem using Dynamic Programming with Bitmasking.

### Optimized Python 3 Solution

```python
def solution(seats: list[list[str]]) -> int:
    """Calculates the maximum number of students that can take the exam.

    Time Complexity: O(m * F(n)^2), where m is the number of rows, n is the number of
                     columns, and F(n) is the n-th Fibonacci number representing
                     the valid non-adjacent seating masks per row (F(8) = 55).
                     For n <= 8, this executes virtually instantaneously.
    Space Complexity: O(2^n) to store DP state transitions for the previous row.
    """
    if not seats or not seats[0]:
        return 0

    m, n = len(seats), len(seats[0])

    # Convert broken seats into bitmasks per row
    broken_masks = []
    for row in seats:
        mask = 0
        for j, ch in enumerate(row):
            if ch == '#':
                mask |= (1 << j)
        broken_masks.append(mask)

    # Precalculate valid masks and student counts per row
    valid_masks_per_row = []
    for r in range(m):
        row_masks = []
        for mask in range(1 << n):
            # Mask is valid if no adjacent seats sit together and no broken seats are used
            if not (mask & (mask << 1)) and not (mask & broken_masks[r]):
                row_masks.append((mask, bin(mask).count('1')))
        valid_masks_per_row.append(row_masks)

    # dp stores a mapping of {prev_row_mask: max_students}
    dp = {0: 0}

    for r in range(m):
        next_dp = {}
        for prev_mask, students in dp.items():
            for curr_mask, count in valid_masks_per_row[r]:
                # Ensure no diagonal cheating (upper-left and upper-right)
                if not (curr_mask & (prev_mask << 1)) and not (curr_mask & (prev_mask >> 1)):
                    new_total = students + count
                    if new_total > next_dp.get(curr_mask, -1):
                        next_dp[curr_mask] = new_total
        dp = next_dp

    return max(dp.values()) if dp else 0
```

### Key Optimizations & Design Choices
1. **Bitmask Representation**: Seats are represented as bits (1 = occupied, 0 = empty/broken). Operations like adjacent seat checks (`mask & (mask << 1)`) and diagonal sightlines (`curr_mask & (prev_mask << 1)`) are performed via bitwise operations in $O(1)$ time.
2. **Precalculated Row Constraints**: Broken seats and invalid horizontal configurations are filtered out before running DP transitions, drastically reducing search space.
3. **Space Compression**: Only state transitions for the immediate previous row (`dp` dictionary) are stored, minimizing memory footprint from $O(m \cdot 2^n)$ down to $O(2^n)$.
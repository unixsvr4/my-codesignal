"""
Solution for: maximum_students_taking_exam_already_covered_as_95_alternative_cleaner_version
"""

Here is the clean, optimized Python 3 solution using Row-by-Row Bitmask Dynamic Programming.

### Python 3 Solution

```python
class Solution:
    def maxStudents(self, seats: list[list[str]]) -> int:
        """
        Calculates the maximum number of students that can sit for the exam
        without any student being able to cheat under the given constraints.

        Time Complexity:
            O(m * 3^n) worst-case, where m is the number of rows and n is the number 
            of columns (n <= 8). Submask iteration combined with DP state pruning 
            ensures execution in a few milliseconds.

        Space Complexity:
            O(2^n) to store DP states for the row bitmasks.
        """
        m, n = len(seats), len(seats[0])

        # Bitmask for each row where bit `c` is 1 if seat (r, c) is available ('.')
        valid_seats = []
        for row in seats:
            mask = 0
            for c in range(n):
                if row[c] == '.':
                    mask |= (1 << c)
            valid_seats.append(mask)

        def is_valid_row(mask: int) -> bool:
            """Check if no two students sit adjacent to each other in the same row."""
            return (mask & (mask >> 1)) == 0

        # dp maps {row_mask: max_students} up to the previous row
        dp = {0: 0}

        for r in range(m):
            row_avail = valid_seats[r]
            next_dp = {}

            # Iterate through all valid submasks of available seats for current row
            submask = row_avail
            while True:
                if is_valid_row(submask):
                    cnt = bin(submask).count('1')
                    max_prev = -1

                    for prev_mask, prev_cnt in dp.items():
                        # Check upper-left (prev_mask << 1) and upper-right (prev_mask >> 1) conflicts
                        if not (submask & (prev_mask << 1)) and not (submask & (prev_mask >> 1)):
                            if prev_cnt > max_prev:
                                max_prev = prev_cnt

                    if max_prev != -1:
                        next_dp[submask] = max_prev + cnt

                if submask == 0:
                    break
                submask = (submask - 1) & row_avail

            dp = next_dp

        return max(dp.values()) if dp else 0
```

### Key Optimization Details
1. **Submask Iteration (`submask = (submask - 1) & row_avail`)**: Instead of iterating over all $2^n$ possible row states, this technique visits only valid submasks of the available seats for row `r`, cutting down redundant state transitions.
2. **Bitwise Conflict Checks**:
   - `mask & (mask >> 1)` checks for same-row adjacent placement.
   - `submask & (prev_mask << 1)` checks for upper-left seat conflicts.
   - `submask & (prev_mask >> 1)` checks for upper-right seat conflicts.
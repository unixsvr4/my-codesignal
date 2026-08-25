"""
Solution for: student_attendance_record_ii
"""

Here is the optimized, production-ready Python 3 solution for the **Student Attendance Record II** task.

### Optimized Python 3 Solution

```python
def solution(n: int) -> int:
    """Calculates the number of eligible student attendance records of length n.
    
    An attendance record is valid if it contains:
    1. Strictly fewer than 2 'A' (absent) characters total.
    2. No 3 or more consecutive 'L' (late) characters.

    Time Complexity: O(n) - Performs a single loop with constant-time state transitions.
    Space Complexity: O(1) - Maintains state across a fixed set of 6 variables.

    :param n: Length of the attendance record.
    :return: Total valid records modulo 10^9 + 7.
    """
    if n == 0:
        return 1

    MOD = 10**9 + 7

    # State layout:
    # dp[0]: 0 'A', 0 consecutive 'L'
    # dp[1]: 0 'A', 1 consecutive 'L'
    # dp[2]: 0 'A', 2 consecutive 'L'
    # dp[3]: 1 'A', 0 consecutive 'L'
    # dp[4]: 1 'A', 1 consecutive 'L'
    # dp[5]: 1 'A', 2 consecutive 'L'
    dp = [1, 0, 0, 0, 0, 0]

    for _ in range(n):
        s0, s1, s2, s3, s4, s5 = dp

        # Sum of states without 'A'
        no_a_sum = (s0 + s1 + s2) % MOD
        # Sum of states with 1 'A'
        with_a_sum = (s3 + s4 + s5) % MOD

        # Transitions:
        # - Append 'P' to no-'A' states -> resets consecutive 'L' to 0
        # - Append 'L' shifts consecutive 'L' count by 1
        # - Append 'A' converts no-'A' states into 1-'A' state with 0 consecutive 'L'
        # - Append 'P' to 1-'A' states -> resets consecutive 'L' to 0
        dp[0] = no_a_sum
        dp[1] = s0
        dp[2] = s1
        dp[3] = (no_a_sum + with_a_sum) % MOD
        dp[4] = s3
        dp[5] = s4

    return sum(dp) % MOD
```

### Key Optimizations & Code Integrity Improvements:
1. **Space Complexity Optimization ($O(N) \rightarrow O(1)$)**: 
   The original solution constructed a 3D array of size $(n + 1) \times 2 \times 3$, resulting in unnecessary $O(N)$ auxiliary memory overhead. Since state transitions at step $i$ depend only on step $i-1$, we reduce the memory footprint to 6 scalar variables.
2. **Reduced Modular Redundancy**: 
   Intermediate sums (`no_a_sum` and `with_a_sum`) are pre-calculated to reduce redundant addition operations and keep individual additions bounded within `MOD`.
3. **Clean Code Structure**: 
   Variables are explicitly unpacked for readability, maintaining auditability and enterprise standard readability.
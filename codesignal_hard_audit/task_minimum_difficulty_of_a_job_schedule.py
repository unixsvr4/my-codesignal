"""
Solution for: minimum_difficulty_of_a_job_schedule
"""

Here is the optimized, production-ready Python 3 solution using dynamic programming with a monotonic stack.

### Optimized Python 3 Solution

```python
def solution(jobDifficulty: list[int], d: int) -> int:
    """Calculates the minimum difficulty to schedule jobs over 'd' days.

    Time Complexity: O(n * d) where n is the number of jobs and d is the number of days.
                     Each job is pushed and popped from the monotonic stack at most once per day.
    Space Complexity: O(n) auxiliary space to store the DP array and monotonic stack.
    """
    n = len(jobDifficulty)
    if n < d:
        return -1

    # Base case: Day 1 initialization
    dp = [0] * n
    max_diff = 0
    for i in range(n):
        max_diff = max(max_diff, jobDifficulty[i])
        dp[i] = max_diff

    # Transition for Day 2 to Day d using a Monotonic Stack
    for day in range(2, d + 1):
        new_dp = [0] * n
        # Stack stores tuples of (job_difficulty, min_prev_dp, cumulative_min_dp)
        stack = []

        for i in range(day - 1, n):
            min_prev_dp = dp[i - 1]

            # Maintain monotonic decreasing stack of job difficulties
            while stack and stack[-1][0] <= jobDifficulty[i]:
                _, popped_min_prev, _ = stack.pop()
                min_prev_dp = min(min_prev_dp, popped_min_prev)

            # Difficulty if the current job starts a new range block
            current_dp = jobDifficulty[i] + min_prev_dp

            # Compare with the running minimum from remaining stack elements
            if stack:
                current_dp = min(current_dp, stack[-1][2])

            stack.append((jobDifficulty[i], min_prev_dp, current_dp))
            new_dp[i] = current_dp

        dp = new_dp

    return dp[-1]
```

### Optimization Highlights
1. **Time Complexity Optimization ($O(n \cdot d)$ vs $O(n^2 \cdot d)$)**: 
   The naive approach recomputed the maximum difficulty subarray for every possible partition point. By maintaining a **monotonic decreasing stack**, we aggregate sub-problem results in $O(1)$ amortized time per job per day.
2. **Space Complexity Optimization ($O(n)$ vs $O(n \cdot d)$)**:
   Instead of storing a full 2D matrix of size $(n + 1) \times (d + 1)$, space is reduced to $O(n)$ by maintaining only the previous day's state (`dp`) and the current day's state (`new_dp`).
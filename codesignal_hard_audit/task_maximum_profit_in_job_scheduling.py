"""
Solution for: maximum_profit_in_job_scheduling
"""

Here is an optimized, clean Python 3 solution for the **Maximum Profit in Job Scheduling** task.

### Python 3 Solution

```python
import bisect

def solution(startTime: list[int], endTime: list[int], profit: list[int]) -> int:
    """
    Calculates the maximum profit obtainable from non-overlapping jobs using Dynamic Programming
    and Binary Search.

    Time Complexity:
        O(N log N) - Sorting N jobs takes O(N log N) time. For each of the N jobs, 
        a binary search (bisect_right) takes O(log N) time. Overall time complexity is O(N log N).

    Space Complexity:
        O(N) - O(N) space is required to store the job tuples, end times array, and DP table.
    """
    if not startTime or not endTime or not profit:
        return 0

    # Combine jobs and sort primarily by end time
    jobs = sorted(zip(endTime, startTime, profit))
    
    # Extract end times for efficient binary searching
    end_times = [job[0] for job in jobs]
    
    n = len(jobs)
    # dp[i] represents the maximum profit achievable using a subset of the first i jobs
    dp = [0] * (n + 1)

    for i, (e, s, p) in enumerate(jobs, 1):
        # Find the index of the latest job that finishes on or before the current job's start time s.
        # bisect_right returns the count of jobs in jobs[:i-1] with end_time <= s.
        prev_job_idx = bisect.bisect_right(end_times, s, 0, i - 1)
        
        # Max profit either excluding the current job (dp[i - 1]) 
        # or including it (dp[prev_job_idx] + profit)
        dp[i] = max(dp[i - 1], dp[prev_job_idx] + p)

    return dp[n]
```

### Key Optimizations & Refinements:
1. **In-place Range Bounding**: Uses Python's native `bisect.bisect_right` with `hi = i - 1` parameter to search directly within the valid sub-slice of `end_times` without slicing or padding the array.
2. **Memory Efficiency**: Eliminates redundant temporary lists and unnecessary linear array prepending.
3. **Robustness**: Handles empty input edge cases safely.
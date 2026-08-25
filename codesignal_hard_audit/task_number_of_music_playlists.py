"""
Solution for: number_of_music_playlists
"""

Here is an audit of the provided task and an optimized solution.

### Audit Summary
- **Correctness**: The dynamic programming state logic in the provided reference solution is correct.
- **Optimization**: The reference implementation uses a 2D matrix of size `(goal + 1) x (n + 1)`, requiring $O(\text{goal} \times n)$ space. Since state `dp[i]` only depends on state `dp[i-1]`, space complexity can be optimized to $O(n)$ by using a 1D DP array updated backwards.

---

### Optimized Python 3 Solution

```python
def solution(n: int, goal: int, k: int) -> int:
    """
    Calculates the number of valid music playlists of length `goal` using `n` unique songs,
    ensuring every song is played at least once and songs are repeated only after `k` other songs.

    Dynamic Programming Approach:
    - dp[j] represents the number of valid playlists of current length containing `j` unique songs.
    - Standard transition:
        - Add a new song: dp[j-1] * (n - j + 1)
        - Replay an existing song (only if j > k): dp[j] * (j - k)

    Time Complexity: O(goal * n) - We iterate `goal` times, and each step updates up to `n` states.
    Space Complexity: O(n) - Optimized from O(goal * n) using a 1D state array.
    """
    MOD = 10**9 + 7
    
    # dp[j] stores the number of playlists of current length with j unique songs
    dp = [0] * (n + 1)
    dp[0] = 1  # Base case: 0 songs played, 0 unique songs

    for i in range(1, goal + 1):
        # Iterate backwards to update states in-place without overwriting previous step's data
        for j in range(min(i, n), 0, -1):
            # Play a new song (choose from the remaining n - (j - 1) unplayed songs)
            ways = dp[j - 1] * (n - j + 1)
            
            # Replay an existing song (can choose from j - k eligible songs)
            if j > k:
                ways += dp[j] * (j - k)
                
            dp[j] = ways % MOD
            
        # A non-empty playlist cannot contain 0 unique songs
        dp[0] = 0

    return dp[n]
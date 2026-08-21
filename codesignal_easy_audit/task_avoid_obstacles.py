"""
Solution for: avoid_obstacles
"""

```python
def avoidObstacles(inputArray: list[int]) -> int:
    """
    Finds the minimal length of a jump that allows avoiding all obstacles.

    Given an array of integers 'inputArray' representing the positions of obstacles,
    this function determines the smallest positive integer 'L' (jump length)
    such that none of its multiples (L, 2L, 3L, ...) coincide with any obstacle position.

    For example:
    If inputArray = [5, 3, 6, 7, 9], the output is 4.
    - L=1 hits 3, 5, 6, 7, 9.
    - L=2 hits 6.
    - L=3 hits 3, 6, 9.
    - L=4 lands at 4, 8, 12, ... None of these hit [5, 3, 6, 7, 9]. So, 4 is minimal.

    Args:
        inputArray: A non-empty array of integers, where each integer represents
                    the position of an obstacle.
                    Constraints:
                    1 <= inputArray.length <= 1000
                    1 <= inputArray[i] <= 1000
                    All inputArray[i] are unique.

    Returns:
        The minimal positive integer jump length 'L' that avoids all obstacles.

    Time Complexity:
        O(N + M log M), where N is the length of `inputArray` and M is the
        maximum obstacle position in `inputArray`.
        - Converting `inputArray` to a set takes O(N) time.
        - Finding the maximum obstacle takes O(N) time.
        - The outer loop iterates for `L` from 1 up to `M+1`.
        - The inner loop for each `L` checks multiples up to `M`. The total number
          of checks across all `L` values is approximately `M * (1/1 + 1/2 + ... + 1/M)`,
          which is `M * H_M` (M-th harmonic number), approximately `M * log M`.
        Given N, M <= 1000, this is highly efficient (e.g., for N=1000, M=1000,
        it's roughly 1000 + 1000 * log(1000) ~ 11,000 operations).

    Space Complexity:
        O(N), where N is the length of `inputArray`.
        - A set `obstacle_set` is created to store obstacle positions. It will store
          exactly N elements.
    """
    # Convert the list of obstacles to a set for O(1) average-case lookup time.
    # This is more efficient than repeatedly searching in a list (which would be O(N) per search).
    obstacle_set = set(inputArray)

    # Determine the maximum obstacle position.
    # This helps in setting an upper bound for checking multiples of L.
    # The maximum possible jump length L could be max_obstacle + 1.
    max_obstacle = max(inputArray)

    # Iterate through possible jump lengths L, starting from 1.
    # The smallest possible jump length is 1.
    # The largest possible jump length we might need to check is max_obstacle + 1.
    # For example, if obstacles are [1, 2, 3], max_obstacle is 3, L=4 is the answer.
    # The range goes up to max_obstacle + 1 (inclusive), so `range(1, max_obstacle + 2)`.
    for L in range(1, max_obstacle + 2):
        is_safe = True
        # Check if any multiple of L coincides with an obstacle.
        # We only need to check multiples up to max_obstacle.
        # If a multiple > max_obstacle is an obstacle, it wouldn't be in inputArray.
        current_pos = L
        while current_pos <= max_obstacle:
            if current_pos in obstacle_set:
                is_safe = False
                break  # L is not safe, move to the next L
            current_pos += L
        
        if is_safe:
            return L

    # This part of the code should theoretically not be reached because
    # L = max_obstacle + 1 will always be a safe jump length, and the loop
    # for L covers this case, ensuring a value is always returned.
```
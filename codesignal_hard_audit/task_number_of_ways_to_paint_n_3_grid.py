"""
Solution for: number_of_ways_to_paint_n_3_grid
"""

### Task Audit & Code Review

#### Quality Assessment
* **Correctness**: The core logic correctly models the dynamic programming transitions between two state classes: 2-color patterns (`ABA`) and 3-color patterns (`ABC`).
* **Time Complexity**: $\mathcal{O}(n)$ — Performs a single loop of $n - 1$ iterations with constant time arithmetic operations.
* **Space Complexity**: $\mathcal{O}(1)$ — Uses only scalar variables to maintain state.
* **Code Style & Readability**: The original code is concise and correct, but can be improved with standard Python 3 type hints, clean PEP 8 formatting, and an explicit docstring detailing the algorithmic complexity and state transitions.

---

### Optimized Python 3 Solution

```python
def solution(n: int) -> int:
    """Calculates the number of valid ways to paint an n x 3 grid using 3 colors.

    No two adjacent cells (horizontally or vertically) can share the same color.

    Time Complexity: O(n) - Single pass loop with constant time state updates.
    Space Complexity: O(1) - Constant auxiliary space used.

    Args:
        n (int): The number of rows in the grid (n >= 1).

    Returns:
        int: The total number of valid colorings modulo 10^9 + 7.
    """
    MOD = 10**9 + 7

    # aba_count: Number of valid colorings for the current row using 2 colors (e.g., Red-Yellow-Red)
    # abc_count: Number of valid colorings for the current row using 3 colors (e.g., Red-Yellow-Green)
    aba_count, abc_count = 6, 6

    for _ in range(1, n):
        # Transitions from previous row:
        # - ABA pattern can transition to 3 ABA patterns and 2 ABC patterns.
        # - ABC pattern can transition to 2 ABA patterns and 2 ABC patterns.
        next_aba = (3 * aba_count + 2 * abc_count) % MOD
        next_abc = (2 * aba_count + 2 * abc_count) % MOD
        aba_count, abc_count = next_aba, next_abc

    return (aba_count + abc_count) % MOD
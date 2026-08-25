"""
Solution for: n_queens
"""

### Audit Summary

The original implementation uses an `is_safe` function that iterates through all previously placed queens for every candidate position. This results in an $O(\text{row})$ safety check per state, leading to an overall time complexity of $O(N! \cdot N)$ for backtracking.

By introducing $O(1)$ lookup arrays (or boolean tracking vectors) for columns, main diagonals, and anti-diagonals, we eliminate the linear search inside the backtracking loop. This optimizes state validation to constant time $O(1)$, significantly reducing runtime for larger values of $N$.

---

### Optimized Python 3 Solution

```python
def solution(n: int) -> list[list[str]]:
    """
    Solves the N-Queens problem by returning all distinct board configurations.

    Time Complexity: O(N!) - Backtracking explores valid placements with dynamic pruning.
                            O(1) safety checks per state transition.
    Space Complexity: O(N) - Recursion depth of N and boolean lookup arrays of size O(N)
                             (excluding the output space).
    """
    results = []
    board = [0] * n
    
    # Track occupied columns and diagonals in O(1) time
    cols = [False] * n
    diag1 = [False] * (2 * n - 1)  # Main diagonals: (row - col + n - 1)
    diag2 = [False] * (2 * n - 1)  # Anti diagonals: (row + col)

    def backtrack(row: int) -> None:
        if row == n:
            # Pre-construct board layout
            results.append(["." * c + "Q" + "." * (n - c - 1) for c in board])
            return

        for col in range(n):
            d1 = row - col + n - 1
            d2 = row + col

            if not (cols[col] or diag1[d1] or diag2[d2]):
                # Place queen & update state
                cols[col] = diag1[d1] = diag2[d2] = True
                board[row] = col

                backtrack(row + 1)

                # Revert state (backtrack)
                cols[col] = diag1[d1] = diag2[d2] = False

    backtrack(0)
    return results
```

---

### Key Improvements

1. **$O(1)$ Safety Checks**: Replaced loop-based collision detection with boolean lookup arrays for columns (`cols`), main diagonals (`diag1`), and anti-diagonals (`diag2`).
2. **Memory Efficiency**: Avoids dynamic array slicing or set allocations during recursion, maintaining fixed-size primitive arrays.
3. **Clean Code Standards**: Includes explicit type annotations and concise docstrings detailing asymptotic complexity in compliance with enterprise repository guidelines.
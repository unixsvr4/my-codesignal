"""
Solution for: chess_knight
"""

### QA Audit Summary

* **Task Name:** Chess Knight
* **Correctness & Logic:** The existing implementation correctly converts algebraic chess notation (e.g., `"a1"`) into zero-indexed Cartesian coordinates $(x, y)$ and tests all 8 valid knight vectors against the standard $8 \times 8$ chessboard boundaries.
* **Code Quality & Optimization:**
  * The logic is already optimal at $O(1)$ time and space complexity.
  * Replaced the explicit `for` loop with a pythonic `sum(...)` over a tuple of move deltas to improve readability and performance.
  * Added type annotations and structured docstrings detailing time and space complexity.

---

### Optimized Python 3 Solution

```python
def solution(cell: str) -> int:
    """
    Calculates the number of valid moves a knight can make from a given cell
    on a standard 8x8 chessboard.

    Time Complexity: O(1) - Evaluates a fixed set of 8 relative knight moves.
    Space Complexity: O(1) - Uses a constant amount of extra space.

    :param cell: Cell coordinate in standard chess notation (e.g., "a1", "h8").
    :return: Total number of valid board positions reachable in one knight move.
    """
    # Convert chess notation (e.g., "a1") to 0-indexed integer coordinates (0..7)
    col = ord(cell[0]) - ord('a')
    row = int(cell[1]) - 1

    # 8 distinct L-shaped displacements for a chess knight
    moves = (
        (-2, -1), (-2, 1), (-1, -2), (-1, 2),
        (1, -2), (1, 2), (2, -1), (2, 1)
    )

    # Count moves that stay within board bounds [0, 7]
    return sum(0 <= col + dc < 8 and 0 <= row + dr < 8 for dc, dr in moves)
```
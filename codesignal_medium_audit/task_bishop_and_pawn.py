"""
Solution for: bishop_and_pawn
"""

### Code Review & Audit

**Task Name:** Bishop and Pawn  
**Language:** Python 3  
**Audit Findings:**
1. **Correctness:** The logic holds. A bishop captures diagonally, which mathematically corresponds to equal absolute differences in horizontal (column) and vertical (row) coordinates.
2. **Optimization Opportunity:** Replacing `int(bishop[1])` with `ord(bishop[1])` avoids string-to-int parsing overhead and unifies character coordinate conversions.
3. **Robustness & Type Hinting:** Adding explicit type annotations and standard format docstrings ensures repository compliance and maintainability.

---

### Optimized Python 3 Solution

```python
def solution(bishop: str, pawn: str) -> bool:
    """
    Determines whether a bishop can capture a pawn in a single move on an empty chessboard.

    A bishop moves diagonally any number of squares. Two positions lie on the same 
    diagonal if and only if the absolute difference between their column coordinates 
    is equal to the absolute difference between their row coordinates.

    :param bishop: Algebraic notation position of the bishop (e.g., "a1").
    :param pawn: Algebraic notation position of the pawn (e.g., "c3").
    :return: True if the bishop can capture the pawn in one move, False otherwise.

    Time Complexity: O(1) - Performs constant-time character arithmetic.
    Space Complexity: O(1) - Uses constant auxiliary memory.
    """
    col_diff = abs(ord(bishop[0]) - ord(pawn[0]))
    row_diff = abs(ord(bishop[1]) - ord(pawn[1]))
    
    return col_diff == row_diff
```
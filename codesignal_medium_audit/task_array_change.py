"""
Solution for: array_change
"""

### Quality Assurance & Audit Review

#### Audit Findings:
1. **Side-Effects / Input Mutation**: The original code mutates `inputArray` in-place. Modifying input arguments directly can lead to unintended side-effects in caller contexts or concurrent environments.
2. **Readability & Maintenance**: Modern Python standard practices (PEP 8, type hints) are recommended for enterprise repositories to enhance type safety and maintainability.
3. **Logic Accuracy**: The greedy approach implemented is optimal. Since each element `inputArray[i]` must be strictly greater than `inputArray[i - 1]`, making `inputArray[i] = inputArray[i - 1] + 1` whenever `inputArray[i] <= inputArray[i - 1]` yields the minimal total moves required.

---

### Optimized Python 3 Solution

```python
from typing import List


def solution(input_array: List[int]) -> int:
    """Calculates the minimum number of moves required to make the array strictly increasing.

    In one move, any element can be incremented by 1. The algorithm tracks the
    expected minimum value for each position iteratively without modifying the
    original input array.

    Args:
        input_array (List[int]): A list of integers.

    Returns:
        int: The minimum number of moves required.

    Complexity:
        Time Complexity: O(n) - Single linear pass through the array of length n.
        Space Complexity: O(1) - Uses a constant amount of extra memory.
    """
    if not input_array:
        return 0

    total_moves = 0
    prev_val = input_array[0]

    for curr_val in input_array[1:]:
        if curr_val <= prev_val:
            needed = prev_val - curr_val + 1
            total_moves += needed
            prev_val += 1
        else:
            prev_val = curr_val

    return total_moves
```
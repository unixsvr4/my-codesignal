"""
Solution for: knapsack_light
"""

Here is the optimized, clean Python 3 solution for the **Knapsack Light** task.

```python
def solution(value1: int, weight1: int, value2: int, weight2: int, maxW: int) -> int:
    """Calculates the maximum value obtainable from two items within a weight limit.

    Time Complexity: O(1) - Constant time evaluation using fixed conditional checks.
    Space Complexity: O(1) - Uses a constant amount of memory.
    """
    # Case 1: Both items can be carried together
    if weight1 + weight2 <= maxW:
        return value1 + value2

    # Case 2: Either item can fit individually, take the one with higher value
    if weight1 <= maxW and weight2 <= maxW:
        return max(value1, value2)

    # Case 3: Only item 1 fits
    if weight1 <= maxW:
        return value1

    # Case 4: Only item 2 fits
    if weight2 <= maxW:
        return value2

    # Case 5: Neither item fits
    return 0
```

### Key Audit Points:
- **Correctness & Edge Cases:** Handles all scenarios (taking both items, taking either item, taking only one valid item, or taking zero items when weights exceed `maxW`).
- **Readability & Maintenance:** Replaces complex nesting with early returns and clear conditional logic.
- **Performance:** Executes in $O(1)$ time and $O(1)$ auxiliary space without any external library dependencies.
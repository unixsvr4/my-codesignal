"""
Solution for: growing_plant
"""

An optimal Python 3 solution for the `growingPlant` task.

### Solution

```python
def solution(upSpeed: int, downSpeed: int, desiredHeight: int) -> int:
    """Calculates the number of days for a plant to reach or exceed desiredHeight.

    Time Complexity: O(1) - Direct mathematical calculation.
    Space Complexity: O(1) - No extra space used.
    """
    if upSpeed >= desiredHeight:
        return 1

    # On the last day, the plant reaches desiredHeight during daytime without shrinking at night.
    # Therefore, (N - 1) daily net cycles + upSpeed >= desiredHeight.
    # Using integer ceiling division: ceil(A / B) = (A + B - 1) // B
    net_growth = upSpeed - downSpeed
    remaining_height = desiredHeight - upSpeed

    return 1 + (remaining_height + net_growth - 1) // net_growth
```

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(1)$. The solution executes a simple conditional check and arithmetic operations in constant time.
- **Space Complexity:** $\mathcal{O}(1)$. Memory usage remains constant regardless of input values.
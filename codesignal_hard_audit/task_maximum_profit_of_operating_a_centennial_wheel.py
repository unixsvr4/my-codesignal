"""
Solution for: maximum_profit_of_operating_a_centennial_wheel
"""

An optimized Python 3 solution for the **Centennial Wheel** task.

### Solution

```python
def solution(customers: list[int], boardingCost: int, runningCost: int) -> int:
    """Calculates the minimum number of rotations to achieve maximum profit.

    Time Complexity: O(N) where N is the length of `customers`.
    Space Complexity: O(1) auxiliary space.
    """
    max_profit = 0
    best_rotations = -1

    waiting = 0
    boarded_total = 0
    n = len(customers)

    # 1. Process customer arrivals during scheduled rotations
    for i, arrivals in enumerate(customers):
        waiting += arrivals
        board = min(4, waiting)
        waiting -= board
        boarded_total += board

        rotations = i + 1
        profit = boarded_total * boardingCost - rotations * runningCost
        if profit > max_profit:
            max_profit = profit
            best_rotations = rotations

    # 2. Mathematically process remaining waiting customers if full rotations are profitable
    if waiting > 0 and 4 * boardingCost > runningCost:
        rotations = n

        full_rotations = waiting // 4
        rem = waiting % 4

        # Full gondola rotations (4 people each) strictly increase total profit
        if full_rotations > 0:
            rotations += full_rotations
            boarded_total += full_rotations * 4
            profit = boarded_total * boardingCost - rotations * runningCost
            if profit > max_profit:
                max_profit = profit
                best_rotations = rotations

        # Remaining partial gondola rotation
        if rem > 0:
            rotations += 1
            boarded_total += rem
            profit = boarded_total * boardingCost - rotations * runningCost
            if profit > max_profit:
                max_profit = profit
                best_rotations = rotations

    return best_rotations if max_profit > 0 else -1
```

### Key Optimizations & Complexity
- **Time Complexity:** $\mathcal{O}(N)$, where $N$ is the length of `customers`. After processing customer arrivals in a single pass, remaining queue processing is calculated in $\mathcal{O}(1)$ time using integer division rather than step-by-step simulation.
- **Space Complexity:** $\mathcal{O}(1)$ auxiliary space as state variables (`waiting`, `boarded_total`, `profit`) are updated in-place.
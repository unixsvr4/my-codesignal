"""
Solution for: minimum_number_of_refueling_stops
"""

### QA Audit Summary

1. **Input Side Effects**: The original code mutates the input parameter `stations` by calling `stations.append(...)`. Modifying input arguments in place can introduce bugs or unexpected side effects in downstream code.
2. **Readability & Standards**: Variable naming can be improved for clearer intent (`f` $\rightarrow$ `fuel`, `pq` $\rightarrow$ `max_heap`).
3. **Efficiency**: The original approach using a Max-Heap (via inverted values in `heapq`) is optimal ($O(N \log N)$ time, $O(N)$ space). We can refine the implementation using `itertools.chain` to avoid list reallocation or in-place mutation.

---

### Optimized Python 3 Solution

```python
import heapq
from itertools import chain

def solution(target: int, startFuel: int, stations: list[list[int]]) -> int:
    """
    Calculates the minimum number of refueling stops required to reach the target destination.

    Time Complexity: O(N log N), where N is the number of gas stations.
                     Each station is pushed and popped from the max-heap at most once.
    Space Complexity: O(N), to store station fuel amounts in the priority queue.

    :param target: Destination distance in miles.
    :param startFuel: Initial fuel in liters.
    :param stations: List of [position, fuel] for each gas station.
    :return: Minimum number of stops to reach target, or -1 if unreachable.
    """
    max_heap = []
    current_fuel = startFuel
    prev_pos = 0
    stops = 0

    # Chain destination as a dummy station [target, 0] to avoid mutating input list
    for pos, fuel in chain(stations, [(target, 0)]):
        distance = pos - prev_pos
        current_fuel -= distance

        # Refuel from the largest available past station whenever fuel drops below 0
        while current_fuel < 0 and max_heap:
            current_fuel -= heapq.heappop(max_heap)  # Fuel values stored as negative
            stops += 1

        # If still out of fuel and no stations left in heap, target is unreachable
        if current_fuel < 0:
            return -1

        heapq.heappush(max_heap, -fuel)
        prev_pos = pos

    return stops
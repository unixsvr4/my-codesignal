"""
Solution for: gas_station
"""

### Audit Summary

* **Correctness:** The baseline logic is correct and handles the problem constraints properly.
* **Performance:** The original implementation uses `sum(gas)` and `sum(cost)` upfront, which requires two extra full passes over the input lists before running the main loop.
* **Optimization:** The task can be solved in a single pass $O(n)$ time and $O(1)$ space by maintaining a running total (`total_tank`) alongside the current segment's tank (`curr_tank`).

---

### Python 3 Solution

```python
def solution(gas: list[int], cost: list[int]) -> int:
    """
    Finds the starting gas station index to complete a circular trip.

    Time Complexity: O(n) - Single linear pass over the gas and cost arrays.
    Space Complexity: O(1) - Constant auxiliary space used for tracking variables.
    
    :param gas: Amount of gas available at each station.
    :param cost: Amount of gas needed to travel from station i to station i + 1.
    :return: Starting station index if circuit completion is possible, else -1.
    """
    total_tank = 0
    curr_tank = 0
    start_index = 0

    for i in range(len(gas)):
        net_gas = gas[i] - cost[i]
        total_tank += net_gas
        curr_tank += net_gas

        # If the current tank drops below 0, station i cannot be reached 
        # from start_index. Reset start_index to i + 1 and clear curr_tank.
        if curr_tank < 0:
            start_index = i + 1
            curr_tank = 0

    # If total accumulated gas is >= total cost, a valid circuit exists.
    return start_index if total_tank >= 0 else -1
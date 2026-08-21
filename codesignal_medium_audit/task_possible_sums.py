"""
Solution for: possible_sums
"""

Here is the optimized, clean Python 3 solution for the **Possible Sums** task.

### Optimized Python 3 Solution

```python
def solution(coins: list[int], quantity: list[int]) -> int:
    """Calculates the number of distinct positive sums that can be formed.

    Time Complexity: O(N * S), where N is the number of unique coin values and S is
                     the number of possible sums (bounded by the maximum possible sum).
    Space Complexity: O(S), to store unique candidate sums in the set.
    """
    # Group quantities by coin value to eliminate redundant step iterations
    coin_map = {}
    for coin, qty in zip(coins, quantity):
        coin_map[coin] = coin_map.get(coin, 0) + qty

    sums = {0}
    for coin, qty in coin_map.items():
        sums = {s + coin * i for s in sums for i in range(qty + 1)}

    # Exclude 0 from the total count of possible sums
    return len(sums) - 1
```

### Key Optimizations & Improvements:
1. **Coin Value Aggregation (`coin_map`)**: If the `coins` array contains duplicate denominations (e.g., `[10, 10]` with quantities `[2, 3]`), combining them into a single entry (`10` with quantity `5`) significantly reduces the number of outer loop iterations and set rebuilds.
2. **C-Accelerated Set Comprehension**: Constructing the updated sum set via an inline set comprehension (`{s + coin * i for s in sums for i in range(qty + 1)}`) leverages CPython’s underlying C loop optimizations, outperforming explicit nested loops and set union operations (`|=`).
3. **Zero External Dependencies**: Uses built-in dictionary and set structures without requiring module imports.
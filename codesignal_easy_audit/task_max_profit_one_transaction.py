"""
Solution for: max_profit_one_transaction
"""

Here is the Python 3 solution for the `maxProfitOneTransaction` task.

```python
def max_profit_one_transaction(prices: list[int]) -> int:
    """
    Calculates the maximum profit obtainable from a single stock transaction
    (buying on one day and selling on a future day).

    Time Complexity: O(N) where N is the number of elements in prices array.
                     We traverse the array in a single pass.
    Space Complexity: O(1) auxiliary space, using only constant scalar variables.
    """
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit
```
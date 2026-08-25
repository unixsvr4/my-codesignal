"""
Solution for: best_time_to_buy_and_sell_stock_with_cooldown
"""

Here is the optimized, production-ready Python 3 solution.

### Optimized Solution

```python
def solution(prices: list[int]) -> int:
    """Calculates the maximum profit from buying and selling stock with a 1-day cooldown.

    Time Complexity: O(n) - Single pass through the prices array.
    Space Complexity: O(1) - Constant space using dynamic programming state variables.

    :param prices: List of stock prices where prices[i] is the price on day i.
    :return: Maximum achievable profit.
    """
    if not prices:
        return 0

    hold = float("-inf")
    sold = 0
    rest = 0

    for price in prices:
        prev_hold = hold
        prev_sold = sold
        prev_rest = rest

        hold = max(prev_hold, prev_rest - price)
        sold = prev_hold + price
        rest = max(prev_rest, prev_sold)

    return max(sold, rest)
```

### Key Improvements
1. **Space Complexity Optimization ($O(N) \rightarrow O(1)$)**: The original solution allocated three arrays of size $N$ (`hold`, `sold`, and `rest`). Since each day's calculations only depend on the state of the immediately preceding day, we reduce space complexity to $O(1)$ by maintaining scalar state variables.
2. **Robust Initialization**: Initializing `hold` to `float('-inf')` allows us to process the input array seamlessly starting from index 0 without needing explicit conditional checks or array bounds checks for single-element cases.
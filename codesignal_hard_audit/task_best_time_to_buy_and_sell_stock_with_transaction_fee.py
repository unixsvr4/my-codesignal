"""
Solution for: best_time_to_buy_and_sell_stock_with_transaction_fee
"""

### Task Audit & QA Review

1. **Correctness & Logic Analysis**:
   - The state transitions in the dynamic programming approach are correct:
     - `cash`: Max profit on current day if we hold no stock (either rested or sold today).
     - `hold`: Max profit on current day if we hold stock (either rested or bought today).
   - Order of state updates: Updating `cash` first and then `hold` using the updated `cash` does not introduce errors because buying and selling on the same day results in `cash - price = hold + price - fee - price = hold - fee <= hold` (for non-negative `fee`), meaning `hold` remains unchanged in edge cases.

2. **Optimization & Performance**:
   - **Space Complexity Bug**: The original code uses `prices[1:]`, which creates a slice (a full copy of the array of size $N - 1$). This increases auxiliary space complexity to $O(N)$.
   - **Fix**: Iterating using an index loop (`range(1, len(prices))`) or `itertools.islice` preserves $O(1)$ auxiliary space complexity while maintaining $O(N)$ time complexity.

---

### Optimized Python 3 Solution

```python
def solution(prices: list[int], fee: int) -> int:
    """Calculates the maximum profit from trading stock with a transaction fee.

    Time Complexity: O(N) where N is the length of prices, performing a single pass.
    Space Complexity: O(1) auxiliary space, operating with constant memory.

    :param prices: List of stock prices per day.
    :param fee: Integer representing the transaction fee per sale.
    :return: Maximum achievable profit.
    """
    if not prices:
        return 0

    cash = 0
    hold = -prices[0]

    for i in range(1, len(prices)):
        price = prices[i]
        cash = max(cash, hold + price - fee)
        hold = max(hold, cash - price)

    return cash
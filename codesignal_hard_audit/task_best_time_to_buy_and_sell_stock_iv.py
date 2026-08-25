"""
Solution for: best_time_to_buy_and_sell_stock_iv
"""

### Audit Assessment & Optimization Summary

The original solution correctly handles the edge cases (empty prices, $k=0$, and $k \ge n/2$) and runs in $O(n \cdot k)$ time. However, it uses an $O(n \cdot k)$ space DP table (`dp = [[0] * n for _ in range(k + 1)]`), which is unnecessary and can lead to Memory Limit Exceeded (MLE) or excessive memory overhead on large inputs.

#### Key Improvements:
1. **Space Complexity Reduction**: Optimized the space complexity from $O(n \cdot k)$ down to $O(k)$ by keeping track of state vectors (`buy` and `sell`) of size $k + 1$.
2. **Readability & Pythonic Idioms**: Replaced manual index iteration with clear state updates for buying and selling actions.

---

### Optimized Python 3 Solution

```python
def solution(k: int, prices: list[int]) -> int:
    """
    Calculates the maximum profit from at most k stock transactions.

    Time Complexity:
        - O(n) if k >= n // 2 (greedy approach for unlimited transactions).
        - O(n * k) otherwise, where n is the length of prices.

    Space Complexity:
        - O(1) if k >= n // 2.
        - O(k) otherwise, using space-optimized state arrays.
    """
    if not prices or k == 0:
        return 0

    n = len(prices)

    # If k >= n // 2, we can perform as many transactions as we want.
    if k >= n // 2:
        return sum(max(prices[i + 1] - prices[i], 0) for i in range(n - 1))

    # buy[i]: max profit after i-th buy
    # sell[i]: max profit after i-th sell
    buy = [-float('inf')] * (k + 1)
    sell = [0] * (k + 1)

    for price in prices:
        for i in range(1, k + 1):
            buy[i] = max(buy[i], sell[i - 1] - price)
            sell[i] = max(sell[i], buy[i] + price)

    return sell[k]
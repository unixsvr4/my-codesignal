"""
Solution for: deposit_profit
"""

```python
def depositProfit(deposit: int, rate: int, threshold: int) -> int:
    """
    Calculates the number of years required for an initial deposit to reach or exceed
    a specific threshold, given a fixed annual interest rate.

    The interest is compounded annually.

    Args:
        deposit (int): The initial amount of money deposited into the bank account.
                       Constraints: 1 <= deposit <= 100000.
        rate (int): The annual interest rate in percent. For example, 20 means 20%.
                    Constraints: 1 <= rate <= 100.
        threshold (int): The target amount of money that the deposit needs to reach or exceed.
                         Constraints: deposit <= threshold <= 100000.

    Returns:
        int: The minimum number of full years required for the deposit to reach or
             exceed the specified threshold.

    Time Complexity: O(Y), where Y is the number of years required to reach the threshold.
                     In the worst-case scenario (e.g., deposit=1, rate=1%, threshold=100000),
                     Y can be approximately 1157 iterations. Each iteration involves constant
                     time arithmetic operations.
    Space Complexity: O(1), as the solution uses a fixed number of variables regardless of
                      the input values.
    """
    years = 0
    # Use float for current_deposit to handle decimal interest calculations accurately.
    current_deposit = float(deposit)
    
    # Convert the annual interest rate from a percentage to a decimal multiplier.
    # For example, a 20% rate becomes 1.20 (1 + 0.20).
    annual_multiplier = 1 + (rate / 100.0)

    # If the initial deposit already meets or exceeds the threshold, no years are needed.
    if current_deposit >= threshold:
        return 0

    # Continuously apply interest and increment years until the threshold is met.
    while current_deposit < threshold:
        current_deposit *= annual_multiplier
        years += 1

    return years

```
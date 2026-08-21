"""
Solution for: candies
Task ID: candies_distribution
"""

```python
def candies(n: int, m: int) -> int:
    """
    Calculates the total number of candies eaten by n children, given m total candies.
    Each child must eat exactly the same amount of candy.

    Args:
        n (int): The number of children (1 <= n <= 10).
        m (int): The total number of candies (1 <= m <= 1000).

    Returns:
        int: The total number of candies that will be eaten by all children.

    Time complexity: O(1)
        The function performs a constant number of arithmetic operations (integer division and multiplication),
        which do not depend on the magnitude of the input integers n and m.

    Space complexity: O(1)
        The function uses a fixed amount of memory for a few integer variables,
        regardless of the input values.
    """
    # Calculate how many candies each child can eat.
    # Integer division ensures each child eats a whole number of candies.
    candies_per_child = m // n

    # Calculate the total number of candies eaten by all children.
    total_candies_eaten = candies_per_child * n

    return total_candies_eaten

```
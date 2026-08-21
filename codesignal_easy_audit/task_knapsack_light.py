"""
Solution for: knapsack_light
"""

```python
def knapsackLight(value1: int, weight1: int, value2: int, weight2: int, maxWeight: int) -> int:
    """
    Calculates the maximum total value of items that can be taken into a light knapsack.

    Given two items, each with a specific value and weight, and a knapsack with a
    maximum weight capacity, this function determines the maximum total value of
    items that can be taken without exceeding the knapsack's capacity.
    You can choose to take item 1, item 2, both, or neither.

    Args:
        value1 (int): The value of the first item.
        weight1 (int): The weight of the first item.
        value2 (int): The value of the second item.
        weight2 (int): The weight of the second item.
        maxWeight (int): The maximum weight capacity of the knapsack.

    Returns:
        int: The maximum total value of items that can be taken.

    Constraints:
        1 <= value1, weight1, value2, weight2 <= 1000
        1 <= maxWeight <= 2000

    Time Complexity: O(1)
        The function performs a fixed number of comparisons and arithmetic operations.
        The number of operations is constant, regardless of the input values' magnitudes.

    Space Complexity: O(1)
        The function uses a constant amount of extra space for variables.
        The memory usage does not grow with the input values.
    """
    # Initialize max_total_value to 0. This represents the option of taking neither item.
    max_total_value = 0

    # Case 1: Check if both items can be taken.
    # Since all item values are positive (constraint: value >= 1), taking both
    # items is always optimal if their combined weight does not exceed maxWeight.
    if weight1 + weight2 <= maxWeight:
        return value1 + value2
    
    # Case 2: If both items cannot be taken, we must consider taking only one item or neither.
    # Check if item 1 can be taken. If its value is greater than the current max_total_value (0),
    # update max_total_value.
    if weight1 <= maxWeight:
        max_total_value = max(max_total_value, value1)
    
    # Check if item 2 can be taken. If its value is greater than the current max_total_value
    # (which could be 0 or value1 if item 1 fit), update max_total_value.
    if weight2 <= maxWeight:
        max_total_value = max(max_total_value, value2)
            
    # Return the maximum value found among taking neither, only item 1, or only item 2.
    return max_total_value

```
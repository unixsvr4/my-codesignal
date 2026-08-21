"""
Solution for: make_array_consecutive_2
"""

```python
def makeArrayConsecutive2(statues: list[int]) -> int:
    """
    Calculates the minimum number of additional statues needed to arrange
    existing statues consecutively from smallest to largest.

    The problem asks to find how many statues are missing to form a complete
    consecutive sequence between the smallest and largest existing statues.
    For example, if the smallest is 2 and the largest is 8, the ideal sequence
    would be [2, 3, 4, 5, 6, 7, 8]. The total number of statues in this ideal
    sequence is (max_statue_size - min_statue_size + 1).
    The number of additional statues needed is then this ideal total minus
    the number of statues already present.

    Args:
        statues: A list of integers representing the sizes of existing statues.
                 Constraints: 1 <= len(statues) <= 10, 0 <= statues[i] <= 200.
                 All statues[i] are unique.

    Returns:
        An integer representing the minimum number of additional statues needed.

    Time Complexity:
        O(N), where N is the number of statues in the input list.
        This is because finding the minimum and maximum elements in the list
        (using `min()` and `max()`) each requires iterating through the list once.
        Given the constraint N <= 10, this operation is extremely fast.

    Space Complexity:
        O(1), as the solution only uses a few constant-space variables to store
        the minimum statue size, maximum statue size, and the length of the list.
        No additional data structures that scale with input size are created.
    """
    # According to constraints, statues.length is always >= 1,
    # so statues will not be empty.
    # If it were possible for statues to be empty, 0 would be returned.

    min_statue_size = min(statues)
    max_statue_size = max(statues)
    num_existing_statues = len(statues)

    # Calculate the total number of statues that would be in a perfectly
    # consecutive sequence spanning from min_statue_size to max_statue_size (inclusive).
    # For example, if min=2, max=8, the count is (8 - 2 + 1) = 7.
    required_statues_in_range = max_statue_size - min_statue_size + 1

    # The number of additional statues needed is the difference between the
    # total required statues in the range and the number of statues already present.
    additional_statues_needed = required_statues_in_range - num_existing_statues

    return additional_statues_needed

```
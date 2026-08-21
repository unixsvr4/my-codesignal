"""
Solution for: sort_by_height
"""

```python
def sortByHeight(a: list[int]) -> list[int]:
    """
    Rearranges people by their heights in non-descending order without moving trees.

    The value '-1' represents a tree. People's heights are positive integers.

    Args:
        a: A list of integers where a[i] = -1 represents a tree, and
           a[i] > 0 represents a person's height.
           Constraints: 1 <= a.length <= 1000, -1 <= a[i] <= 1000.

    Returns:
        A new list with people's heights sorted in non-descending order,
        while trees remain in their original positions.

    Time Complexity: O(N log N)
        1. Extracting people's heights: Iterating through the input array 'a' takes O(N) time,
           where N is the length of 'a'.
        2. Sorting people's heights: If K is the number of people (K <= N), sorting takes
           O(K log K) time. In the worst case, all elements are people (K = N),
           making this step O(N log N).
        3. Reconstructing the array: Iterating through 'a' again to build the result takes O(N) time.
        The dominant factor is the sorting step, leading to an overall time complexity of O(N log N).

    Space Complexity: O(N)
        1. Storing people's heights: A new list `people_heights` is created. In the worst case,
           all elements in 'a' are people, requiring O(N) space.
        2. Storing the result array: A new list `result` is created, requiring O(N) space.
        Overall, the auxiliary space complexity is O(N).
    """
    # 1. Collect all people's heights into a separate list.
    #    Trees (-1) are ignored in this step.
    people_heights = []
    for height in a:
        if height != -1:
            people_heights.append(height)

    # 2. Sort the collected heights in non-descending order.
    people_heights.sort()

    # 3. Reconstruct the array. Iterate through the original array 'a'.
    #    If an element is a tree (-1), place it directly into the result.
    #    If an element is a person, take the next height from the sorted `people_heights`
    #    list and place it into the result.
    result = []
    height_idx = 0  # Pointer to the next height to use from `people_heights`

    for item in a:
        if item == -1:
            result.append(-1)  # It's a tree, keep its position and value
        else:
            # It's a person, place the next sorted height and advance the pointer
            result.append(people_heights[height_idx])
            height_idx += 1

    return result

```
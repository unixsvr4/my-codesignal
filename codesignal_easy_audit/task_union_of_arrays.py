"""
Solution for: union_of_arrays
"""

```python
def unionOfArrays(arr1: list[int], arr2: list[int]) -> list[int]:
    """
    Returns a new array containing all unique elements from both input arrays.

    The order of elements in the output array does not matter.

    Args:
        arr1: The first array of integers.
        arr2: The second array of integers.

    Returns:
        A list of integers representing the union of arr1 and arr2, with no duplicate elements.

    Time Complexity: O(N + M)
        Where N is the length of arr1 and M is the length of arr2.
        Converting arr1 to a set takes O(N) time on average.
        Converting arr2 to a set takes O(M) time on average.
        The set union operation (set1.union(set2)) takes time proportional to the
        sum of the sizes of the two sets in the worst case, which is O(N + M).
        Converting the resulting set back to a list takes O(U) time, where U is
        the number of unique elements (U <= N + M).
        Therefore, the overall time complexity is dominated by O(N + M).

    Space Complexity: O(N + M)
        In the worst case, all elements in arr1 and arr2 are unique and distinct
        from each other. The intermediate sets (set1, set2, and union_set) will
        store up to N, M, and N + M unique elements respectively.
        Thus, the space complexity is O(N + M).
    """
    # Convert both arrays to sets. This automatically handles uniqueness
    # within each array and provides efficient O(1) average time complexity
    # for element insertion and lookup.
    set1 = set(arr1)
    set2 = set(arr2)

    # Perform a set union operation. This combines all unique elements
    # from both sets into a new set.
    union_set = set1.union(set2)
    # An alternative, more concise way to write the union is using the | operator:
    # union_set = set1 | set2

    # Convert the resulting set back to a list. Since the problem states
    # that the order of elements does not matter, converting a set to a list
    # is perfectly acceptable.
    return list(union_set)

```
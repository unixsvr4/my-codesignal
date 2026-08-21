"""
Solution for: array_replace
"""

```python
def arrayReplace(inputArray: list[int], elemToReplace: int, substitutionElem: int) -> list[int]:
    """
    Replaces all occurrences of a specified element in an array with another element.

    This function iterates through the `inputArray` and for each element, if it
    matches `elemToReplace`, it is replaced by `substitutionElem` in the new array;
    otherwise, the original element is kept.

    Args:
        inputArray: A list of integers to be processed.
        elemToReplace: The integer element to find and replace.
        substitutionElem: The integer element to substitute with.

    Returns:
        A new list of integers with all occurrences of `elemToReplace` replaced
        by `substitutionElem`.

    Complexity:
        Time: O(n), where n is the length of `inputArray`.
              The function iterates through the array once to construct the new list.
        Space: O(n), where n is the length of `inputArray`.
               A new list of the same size as `inputArray` is created to store the results.
    """
    # Using a list comprehension for a concise, readable, and Pythonic solution.
    # For each 'x' in 'inputArray', if 'x' is equal to 'elemToReplace',
    # the new element will be 'substitutionElem'; otherwise, it will be 'x'.
    return [substitutionElem if x == elemToReplace else x for x in inputArray]

```
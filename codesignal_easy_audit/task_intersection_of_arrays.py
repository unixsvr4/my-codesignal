"""
Solution for: intersection_of_arrays
"""

The task requires finding the intersection of two integer arrays, `arr1` and `arr2`, while preserving the frequency of common elements. The order of elements in the output does not matter. Constraints include array lengths up to 1000 and element values between 0 and 1000.

Given the constraint that element values are small and non-negative (0 to 1000), the most efficient approach is to use frequency arrays (lists in Python). This method avoids the overhead of hash map operations (like collisions and dynamic resizing) and provides O(1) access time for counts.

### Approach: Frequency Arrays

1.  **Initialize Frequency Arrays**: Create two frequency arrays, `counts1` and `counts2`, each of size `MAX_VAL + 1` (where `MAX_VAL` is 1000). Initialize all elements to zero.
2.  **Populate `counts1`**: Iterate through `arr1`. For each number `num` in `arr1`, increment `counts1[num]` by one.
3.  **Populate `counts2`**: Iterate through `arr2`. For each number `num` in `arr2`, increment `counts2[num]` by one.
4.  **Build Result**: Initialize an empty list `result`. Iterate from `num = 0` to `MAX_VAL`. For each `num`:
    *   Calculate `min_count = min(counts1[num], counts2[num])`. This is the number of times `num` should appear in the intersection.
    *   Add `num` to the `result` list `min_count` times.
5.  **Return `result`**: The `result` list contains all common elements with their correct frequencies.

### Python 3 Solution

```python
def intersectionOfArrays(arr1: list[int], arr2: list[int]) -> list[int]:
    """
    Finds the intersection of two arrays, respecting element frequencies.
    Leverages the constraint on element values (0 <= arr[i] <= 1000)
    to use frequency arrays for optimal performance.

    Args:
        arr1: The first array of integers.
        arr2: The second array of integers.

    Returns:
        A new array containing all elements common to both arrays,
        with each element appearing as many times as it shows in both.
        The order of elements in the output array does not matter.

    Time Complexity: O(N + M + K), where N is the length of arr1, M is the length of arr2,
                     and K is the maximum possible value of an element (1000 in this case).
                     We iterate through each array once (O(N) and O(M)) to build frequency counts,
                     and then iterate from 0 to K (O(K)) to construct the result.
                     Array access and updates are O(1).
    Space Complexity: O(K + min(N, M)), where K is the maximum possible value of an element.
                      We use two frequency arrays of size K+1 (O(K)) and a result array
                      which can store up to min(N, M) elements (O(min(N, M))).
    """
    MAX_VAL = 1000  # Given constraint: 0 <= arr1[i], arr2[i] <= 1000

    # Create frequency arrays for arr1 and arr2.
    # Size MAX_VAL + 1 to accommodate values from 0 to MAX_VAL.
    counts1 = [0] * (MAX_VAL + 1)
    counts2 = [0] * (MAX_VAL + 1)

    # Populate counts for arr1
    for num in arr1:
        # Ensure num is within expected bounds, though constraints guarantee it.
        # if 0 <= num <= MAX_VAL:
        counts1[num] += 1

    # Populate counts for arr2
    for num in arr2:
        # if 0 <= num <= MAX_VAL:
        counts2[num] += 1

    result = []
    # Iterate through all possible values (0 to MAX_VAL) to find common elements.
    for num in range(MAX_VAL + 1):
        # The number of times 'num' appears in the intersection
        # is the minimum of its counts in both arrays.
        min_count = min(counts1[num], counts2[num])
        
        # Add 'num' to the result 'min_count' times.
        # Using extend with a list multiplication is efficient for adding multiple copies.
        if min_count > 0:
            result.extend([num] * min_count)

    return result

```
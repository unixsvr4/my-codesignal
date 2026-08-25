"""
Solution for: reverse_pairs
"""

Here is the optimized Python 3 solution using a modified **Merge Sort** algorithm. This solution avoids external dependencies, operates in $O(N \log N)$ time, and preserves input data by making a copy of the list.

### Python 3 Implementation

```python
def solution(nums: list[int]) -> int:
    """
    Calculates the number of reverse pairs in the array using modified Merge Sort.
    A reverse pair is defined as (i, j) where 0 <= i < j < len(nums) and nums[i] > 2 * nums[j].

    Time Complexity: O(N log N) - Divide and conquer split takes O(log N) levels, 
                     and counting/merging takes linear O(N) time at each level.
    Space Complexity: O(N) - Uses auxiliary space for array merging and recursion call stack.
    """
    if not nums:
        return 0

    arr = list(nums)  # Work on a copy to avoid mutating the original input

    def merge_sort(left: int, right: int) -> int:
        if left >= right:
            return 0

        mid = (left + right) // 2
        count = merge_sort(left, mid) + merge_sort(mid + 1, right)

        # Count reverse pairs across the two sorted halves
        j = mid + 1
        for i in range(left, mid + 1):
            while j <= right and arr[i] > 2 * arr[j]:
                j += 1
            count += j - (mid + 1)

        # Merge the two sorted halves in place
        temp = []
        l, r = left, mid + 1
        while l <= mid and r <= right:
            if arr[l] <= arr[r]:
                temp.append(arr[l])
                l += 1
            else:
                temp.append(arr[r])
                r += 1
        
        temp.extend(arr[l:mid + 1])
        temp.extend(arr[r:right + 1])
        arr[left:right + 1] = temp

        return count

    return merge_sort(0, len(arr) - 1)
```

### Key Highlights:
1. **No External Libraries**: Standard library built-ins only (replaces non-standard `sortedcontainers`).
2. **Optimal Pointer Sweep**: Since `arr[left..mid]` and `arr[mid+1..right]` are both sorted, pointer `j` only moves forward across iterations of `i`, ensuring the counting step runs in linear $O(N)$ time per merge level.
3. **Precision Safety**: Operates entirely on integer comparison `arr[i] > 2 * arr[j]` to avoid potential float precision bugs associated with division.
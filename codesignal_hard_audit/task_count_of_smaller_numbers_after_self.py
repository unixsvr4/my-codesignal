"""
Solution for: count_of_smaller_numbers_after_self
"""

### QA Repository Audit & Solution Review

#### Audit Notes
The original implementation relies on `sortedcontainers.SortedList`, an external library not included in the standard Python 3 runtime library. Relying on external third-party dependencies for standard repository benchmark tasks can cause standard library runtime failures, deployment incompatibilities, or dependency overhead. 

If replaced with `bisect` and built-in Python lists (`list.insert`), inserting into a list takes $O(N)$ time, resulting in an overall time complexity of $O(N^2)$, which is inefficient for large inputs.

#### Optimized Solution
We can achieve optimal $O(N \log N)$ performance using only standard Python 3 constructs via **Coordinate Compression** combined with a **Fenwick Tree (Binary Indexed Tree)**.

```python
def solution(nums: list[int]) -> list[int]:
    """
    Calculates the number of smaller elements to the right of each element in nums.

    Time Complexity: O(N log N) where N is the length of nums.
                    Coordinate compression takes O(N log N) time, and for each of the
                    N elements, Fenwick Tree query and update operations take O(log N) time.
    Space Complexity: O(N) auxiliary space used for coordinate rank mapping, 
                     the Fenwick tree array, and the result array.
    """
    if not nums:
        return []

    # Map unique elements to 1-based ranks (Coordinate Compression)
    ranks = {val: i + 1 for i, val in enumerate(sorted(set(nums)))}

    # Fenwick Tree (Binary Indexed Tree) initialized with zeros
    tree = [0] * (len(ranks) + 1)

    def update(index: int, delta: int) -> None:
        """Adds delta to element at index and updates the tree."""
        while index < len(tree):
            tree[index] += delta
            index += index & (-index)

    def query(index: int) -> int:
        """Returns the prefix sum from index 1 to index."""
        total = 0
        while index > 0:
            total += tree[index]
            index -= index & (-index)
        return total

    counts = [0] * len(nums)
    
    # Traverse from right to left to count smaller elements already added to the BIT
    for i in range(len(nums) - 1, -1, -1):
        rank = ranks[nums[i]]
        # Query sum of counts for ranks strictly smaller than current rank (rank - 1)
        counts[i] = query(rank - 1)
        # Record current element's presence in the BIT
        update(rank, 1)

    return counts
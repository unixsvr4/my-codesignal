"""
Solution for: longest_consecutive_sequence
"""

### Quality Assurance Audit & Task Review

**Task:** Longest Consecutive Sequence (Task #26)  
**Time Complexity Target:** $O(n)$  
**Space Complexity Target:** $O(n)$  

#### Assessment:
- **Correctness:** The baseline logic correctly identifies sequence starting points (`num - 1 not in num_set`) to avoid redundant iterations, guaranteeing $O(n)$ linear time.
- **Edge Cases Handled:**
  - Empty array `nums = []` returns `0`.
  - Duplicate values are naturally deduplicated by converting `nums` into a Hash Set.
  - Arrays with a single element or all identical elements return `1`.
- **Optimization:** The provided approach using `set` lookups is optimal for standard Python 3 execution.

---

### Optimized Python 3 Implementation

```python
def solution(nums: list[int]) -> int:
    """Calculates the length of the longest sequence of consecutive integers.

    Algorithm:
        1. Convert the input list into a hash set for O(1) average lookup times.
        2. Iterate through unique elements in the set.
        3. Identify the start of a sequence (i.e., `num - 1` is not present).
        4. Count consecutive numbers starting from `num` by incrementing a counter.
        5. Maintain and return the maximum sequence length found.

    Complexity Analysis:
        - Time Complexity: O(n)
          Converting `nums` to a set takes O(n) time. Each number is visited at most
          twice: once during set iteration and once inside the inner loop when counting
          consecutive elements.
        - Space Complexity: O(n)
          Requires O(n) auxiliary space to store unique numbers in the hash set.

    Args:
        nums (list[int]): An unsorted list of integers.

    Returns:
        int: The length of the longest consecutive elements sequence.
    """
    if not nums:
        return 0

    num_set = set(nums)
    longest_streak = 0

    for num in num_set:
        # Check if `num` is the start of a consecutive sequence
        if num - 1 not in num_set:
            current_num = num
            current_streak = 1

            while current_num + 1 in num_set:
                current_num += 1
                current_streak += 1

            longest_streak = max(longest_streak, current_streak)

    return longest_streak
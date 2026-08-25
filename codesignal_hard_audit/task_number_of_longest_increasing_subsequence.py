"""
Solution for: number_of_longest_increasing_subsequence
"""

Here is the optimized, production-grade Python 3 solution using **Coordinate Compression** combined with a **Binary Indexed Tree (Fenwick Tree)**. 

While the standard dynamic programming approach takes $O(N^2)$ time, this implementation optimizes the lookup and update operations to achieve $O(N \log N)$ time complexity.

```python
def solution(nums: list[int]) -> int:
    """Calculates the number of longest strictly increasing subsequences in an array.

    Utilizes Coordinate Compression and a Binary Indexed Tree (Fenwick Tree)
    storing (max_length, count) pairs to efficiently track subsequences.

    Time Complexity: O(N log N) where N is the length of nums.
    Space Complexity: O(N) for coordinate mapping and Fenwick Tree structures.
    """
    if not nums:
        return 0

    # Coordinate compression: map each unique value to a 1-based rank
    ranks = {val: rank for rank, val in enumerate(sorted(set(nums)), start=1)}
    num_ranks = len(ranks)

    # Fenwick Tree arrays tracking [max_length, count]
    tree_len = [0] * (num_ranks + 1)
    tree_cnt = [0] * (num_ranks + 1)

    def query(rank: int) -> tuple[int, int]:
        """Queries the prefix max length and total count in range [1, rank]."""
        max_l, total_c = 0, 0
        while rank > 0:
            l, c = tree_len[rank], tree_cnt[rank]
            if l > max_l:
                max_l = l
                total_c = c
            elif l == max_l:
                total_c += c
            rank -= rank & -rank
        return max_l, total_c

    def update(rank: int, length: int, count: int) -> None:
        """Updates the Fenwick Tree with subsequence length and count at rank."""
        while rank <= num_ranks:
            l = tree_len[rank]
            if length > l:
                tree_len[rank] = length
                tree_cnt[rank] = count
            elif length == l:
                tree_cnt[rank] += count
            rank += rank & -rank

    # Process each number in nums
    for num in nums:
        rank = ranks[num]
        prev_len, prev_cnt = query(rank - 1)
        curr_len = prev_len + 1
        curr_cnt = max(prev_cnt, 1)  # Default count to 1 if no smaller elements exist
        update(rank, curr_len, curr_cnt)

    # Query total maximum length and total count across all ranks
    _, total_count = query(num_ranks)
    return total_count
```

### Key Optimizations & Design Choices
1. **Time Complexity ($O(N \log N)$):** Replacing the inner $O(N)$ scan of DP with Fenwick Tree prefix range queries reduces lookup and update operations to $O(\log N)$ time per element.
2. **Space Complexity ($O(N)$):** Stores discrete rank mappings and Fenwick arrays proportional to the number of unique elements in `nums`.
3. **No External Dependencies:** Built entirely with Python standard types (`list`, `dict`, `set`, `tuple`).
4. **Edge Cases Handled:** Correctly handles empty inputs, duplicate numbers, strictly decreasing sequences, and single-element arrays.
"""
Solution for: palindrome_partitioning_ii
"""

Here is the optimized and clean Python 3 solution for **Palindrome Partitioning II**.

### Optimized Implementation

```python
def solution(s: str) -> int:
    """Calculates the minimum number of cuts needed for a palindrome partitioning of s.

    Time Complexity: O(n^2) where n is the length of s. Outer loop runs n times, 
                     and inner center-expansion loops run up to n/2 times.
    Space Complexity: O(n) auxiliary space for storing the cuts DP array.
    """
    n = len(s)
    if n <= 1:
        return 0

    # cuts[i] stores the minimum cuts needed for prefix s[:i+1]
    # Default to worst case where every character is cut individually (i cuts)
    cuts = list(range(n))

    for center in range(n):
        # Expand for odd-length palindromes centered at `center`
        left, right = center, center
        while left >= 0 and right < n and s[left] == s[right]:
            cuts[right] = 0 if left == 0 else min(cuts[right], cuts[left - 1] + 1)
            left -= 1
            right += 1

        # Expand for even-length palindromes centered between `center` and `center + 1`
        left, right = center, center + 1
        while left >= 0 and right < n and s[left] == s[right]:
            cuts[right] = 0 if left == 0 else min(cuts[right], cuts[left - 1] + 1)
            left -= 1
            right += 1

    return cuts[-1]
```

### Audit & Optimization Summary

1. **Space Complexity Improvement:**
   - **Original:** Used an $O(n^2)$ 2D boolean table `is_pal` to precompute all palindromic substrings.
   - **Optimized:** Reduced auxiliary space from $O(n^2)$ to $O(n)$ by expanding around centers on the fly, maintaining only a single 1D DP array (`cuts`).

2. **Time Complexity Improvement:**
   - Avoids the overhead of a separate 2D DP precomputation step. Center expansion reduces constant factor overhead significantly and short-circuits as soon as character mismatches occur.
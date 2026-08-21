"""
Solution for: are_following_patterns
"""

### Code Audit & Review Summary

The provided solution correctly identifies the two-way mapping (bijection) requirement for pattern matching using two hash maps (`s_to_p` and `p_to_s`). 

#### Key Audit Observations:
1. **Correctness:** The logic is correct and handles edge cases such as length mismatch and mismatched mapping in either direction.
2. **Optimization Potential:** The explicit key-existence checks (`if s in s_to_p`, `if p in p_to_s`) can be streamlined using Python's `dict.setdefault()` method, which reduces dictionary lookups while preserving early termination.
3. **Alternative One-Liner (Set-based):** While `len(set(strings)) == len(set(patterns)) == len(set(zip(strings, patterns)))` is a common Pythonic expression for bijection, it forces full $O(N)$ memory allocation and iteration regardless of early failures. The iterative hash map approach with early exit is preferable for production/enterprise pipelines.

---

### Optimized Python 3 Solution

```python
def solution(strings: list[str], patterns: list[str]) -> bool:
    """Determines whether `strings` follows the pattern given by `patterns`.

    Establishes a strict bi-directional mapping (bijection) between elements
    of both input lists at corresponding indices.

    :param strings: List of string values.
    :param patterns: List of pattern string values.
    :return: True if strings follows patterns, False otherwise.

    Time Complexity: O(N * L) where N is the length of strings/patterns and L
                     is the maximum string length (due to string hashing/comparison).
                     Supports O(1) early exit on pattern mismatch.
    Space Complexity: O(U * L) where U is the number of unique elements, stored in 
                      the mapping dictionaries.
    """
    if len(strings) != len(patterns):
        return False

    s_to_p: dict[str, str] = {}
    p_to_s: dict[str, str] = {}

    for s, p in zip(strings, patterns):
        # setdefault returns existing mapping if key present, else sets and returns new value
        if s_to_p.setdefault(s, p) != p or p_to_s.setdefault(p, s) != s:
            return False

    return True
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N \cdot L)$
  - $N$ is the number of elements in `strings` / `patterns`.
  - $L$ is the average string length.
  - Computing hashes and checking equality for string keys takes $O(L)$ time.
  - In the best case (mismatch at index 0), early termination yields $\mathcal{O}(L)$ runtime.
- **Space Complexity:** $\mathcal{O}(U \cdot L)$
  - $U$ is the number of unique strings/patterns ($\le N$).
  - Storage is bounded by the unique string entries stored across `s_to_p` and `p_to_s`.
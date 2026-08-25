"""
Solution for: wildcard_matching
"""

# Quality Assurance Task Audit Report

**Task Name:** Wildcard Matching  
**Task Number:** 30  
**Audit Scope:** Algorithm efficiency, space complexity, and implementation optimization.

---

### Audit Findings & Recommendations

1. **Space Complexity Issue in Provided Solution:**
   - The original solution utilizes a 2D dynamic programming array of size $(m + 1) \times (n + 1)$, resulting in **$O(m \cdot n)$ space complexity**.
   - For larger input strings, this approach incurs unnecessary memory allocation overhead and potential stack/heap pressures.

2. **Optimization Strategy:**
   - A **Greedy / Two-Pointer** backtracking algorithm optimizes space complexity down to **$O(1)$** auxiliary space without external dependencies.
   - On average, the two-pointer approach performs significantly faster ($O(m + n)$ time complexity on typical inputs), while maintaining a worst-case time complexity of $O(m \cdot n)$.

---

### Optimized Python 3 Implementation

```python
def solution(s: str, p: str) -> bool:
    """
    Determines if an input string matches a pattern with wildcard characters '?' and '*'.

    - '?' Matches any single character.
    - '*' Matches any sequence of characters (including the empty sequence).

    Time Complexity:
        - Average Case: O(m + n), where m is len(s) and n is len(p).
        - Worst Case: O(m * n), occurs when pattern has multiple '*' followed by 
          non-matching sequences.

    Space Complexity:
        - O(1) auxiliary space as it only uses integer pointers.
    """
    s_ptr = p_ptr = 0
    star_idx = -1
    match_idx = 0
    s_len, p_len = len(s), len(p)

    while s_ptr < s_len:
        # Case 1: Exact match or '?' wildcard match
        if p_ptr < p_len and (p[p_ptr] == '?' or p[p_ptr] == s[s_ptr]):
            s_ptr += 1
            p_ptr += 1
        # Case 2: '*' wildcard match found, store checkpoint
        elif p_ptr < p_len and p[p_ptr] == '*':
            star_idx = p_ptr
            match_idx = s_ptr
            p_ptr += 1
        # Case 3: Mismatch after a previous '*', backtrack
        elif star_idx != -1:
            p_ptr = star_idx + 1
            match_idx += 1
            s_ptr = match_idx
        # Case 4: Mismatch with no preceding '*'
        else:
            return False

    # Skip remaining '*' characters in pattern
    while p_ptr < p_len and p[p_ptr] == '*':
        p_ptr += 1

    return p_ptr == p_len
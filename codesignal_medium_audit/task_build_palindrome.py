"""
Solution for: build_palindrome
"""

Here is an enterprise-grade QA code review and optimized solution for the **Build Palindrome** task.

---

### Audit & Analysis

1. **Inefficiency in Original Code**:
   - The naive implementation generates candidate strings and checks if each candidate is a palindrome using full-string reversal (`candidate == candidate[::-1]`).
   - For a string of length $N$, generating candidates and reversing them takes $O(N)$ work per iteration across $N$ iterations, resulting in an overall **$O(N^2)$ time complexity** and excessive string allocations.

2. **Optimization Strategy**:
   - Finding the shortest palindrome by appending characters is equivalent to finding the **longest palindromic suffix** of the original string.
   - Using the **Knuth-Morris-Pratt (KMP) Prefix Function** on `st[::-1] + '#' + st`, we can identify the length of the longest palindromic suffix in linear time $O(N)$.
   - Once the longest palindromic suffix length $L$ is known, we reverse the non-palindromic prefix of length $N - L$ and append it to the original string.

---

### Optimized Python 3 Solution

```python
def solution(st: str) -> str:
    """
    Finds the shortest palindrome that can be obtained by appending 
    the minimum number of characters to the end of the input string.

    Algorithm:
        Uses the KMP prefix function (pi table) on `st[::-1] + '#' + st` 
        to find the length of the longest palindromic suffix in linear time.

    Time Complexity:
        O(N) where N is the length of string `st`.

    Space Complexity:
        O(N) auxiliary space to store the concatenated string and KMP prefix table.
    """
    if not st:
        return ""

    # Reverse string and create KMP target with a delimiter
    rev_st = st[::-1]
    concat = rev_st + "#" + st
    n = len(concat)

    # Compute KMP prefix function (pi table)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and concat[i] != concat[j]:
            j = pi[j - 1]
        if concat[i] == concat[j]:
            j += 1
        pi[i] = j

    # Length of the longest palindromic suffix of `st`
    longest_palindromic_suffix_len = pi[-1]

    # Append the reversed non-palindromic prefix to complete the palindrome
    non_palindromic_prefix_len = len(st) - longest_palindromic_suffix_len
    return st + st[:non_palindromic_prefix_len][::-1]
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(N)$ — Computing the KMP $\pi$ array visits each character at most twice (amortized), eliminating redundant palindrome checks.
- **Space Complexity:** $\mathcal{O}(N)$ — Stores the concatenated string of length $2N + 1$ and an integer array of the same size.
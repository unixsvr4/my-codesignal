"""
Solution for: word_break
"""

### Audit & Code Review

#### Identified Issues in Baseline Solution:
1. **Unnecessary Substring Checks:** The inner loop iterates over all $j \in [0, i)$, attempting to check slices `s[j:i]` of arbitrary lengths. This leads to an $O(N^2 \cdot K)$ time complexity where $N = \text{len}(s)$ and $K$ is substring slice cost.
2. **Lack of Word-Length Bounding:** Many generated substrings have lengths that do not exist in `wordDict`, resulting in redundant hash set queries.

---

### Optimized Solution

We optimize the Dynamic Programming approach by restricting prefix lookups to **only valid word lengths present in `wordDict`**. 

In Python, string hashing and set lookups are implemented natively in C. By slicing only for existing word lengths, we reduce redundant slice allocations and set queries, achieving optimal $O(N \cdot L)$ runtime.

```python
def solution(s: str, wordDict: list[str]) -> bool:
    """
    Determines if string s can be segmented into a space-separated sequence 
    of one or more dictionary words.

    Time Complexity: O(N * L), where N is len(s) and L is the number of unique 
                     word lengths in wordDict. Substring slicing and set lookup 
                     take O(M) where M is max word length.
    Space Complexity: O(N + W), where N is len(s) for the DP table and W is 
                      the total characters in wordDict for the hash set.
    """
    if not s:
        return True
    if not wordDict:
        return False

    word_set = set(wordDict)
    # Deduplicate and sort existing word lengths to prune impossible lookup sizes
    word_lengths = sorted(set(len(w) for w in wordDict))

    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for l in word_lengths:
            if l > i:
                break
            if dp[i - l] and s[i - l:i] in word_set:
                dp[i] = True
                break

    return dp[n]
```

---

### Complexity Breakdown

| Metric | Complexity | Explanation |
| :--- | :--- | :--- |
| **Time Complexity** | $\mathcal{O}(N \cdot L \cdot M)$ | $N = \text{len}(s)$, $L = \text{number of unique word lengths}$, $M = \text{max word length}$. Slices are only evaluated for lengths $l \in L$ where $dp[i - l]$ is `True`. |
| **Space Complexity** | $\mathcal{O}(N + W)$ | $\mathcal{O}(N)$ space for the boolean DP array, and $\mathcal{O}(W)$ space for storing `wordDict` elements in `word_set`. |
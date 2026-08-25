"""
Solution for: concatenated_words
"""

An optimized, clean Python 3 solution to solve the **Concatenated Words** task is provided below.

### Optimized Python 3 Solution

```python
def solution(words: list[str]) -> list[str]:
    """
    Finds all concatenated words in the given list of words.

    A concatenated word is comprised entirely of at least two shorter words 
    from the input list.

    Time Complexity:
        - O(N * L^2) worst-case, where N is the number of words and L is the 
          maximum word length.
        - In practice, pruning using `min_len` and `max_len` bounds reduces the 
          search space drastically to O(N * L * M), where M <= L is the length 
          range of candidate prefixes.

    Space Complexity:
        - O(N * L) for maintaining the look-up hash set `word_set` and the 
          memoization cache `memo`.
    """
    word_set = set(words)
    word_set.discard("")  # Empty strings cannot form valid concatenated words

    if not word_set:
        return []

    min_len = min(len(w) for w in word_set)
    max_len = max(len(w) for w in word_set)
    memo: dict[str, bool] = {}

    def can_form(word: str) -> bool:
        # A word shorter than twice the minimum word length cannot be 
        # formed by two or more words.
        if len(word) < 2 * min_len:
            return False
        if word in memo:
            return memo[word]

        n = len(word)
        # Prefix length cannot exceed max_len, and suffix length must be at least min_len
        upper_bound = min(n - min_len, max_len)

        for i in range(min_len, upper_bound + 1):
            prefix = word[:i]
            if prefix in word_set:
                suffix = word[i:]
                if suffix in word_set or can_form(suffix):
                    memo[word] = True
                    return True

        memo[word] = False
        return False

    return [w for w in words if can_form(w)]
```

### Key Optimizations & QA Highlights

1. **Length Pruning (`min_len` & `max_len`)**:
   - Skips evaluating any word or suffix whose length is less than `2 * min_len`.
   - Restricts split index searching to valid bounds (`range(min_len, min(n - min_len, max_len) + 1)`), avoiding useless slicing operations for prefixes that cannot exist in `word_set`.

2. **Memoization (`memo`)**:
   - Caches sub-problem results across suffix checks to guarantee linear DP branching per word length.

3. **Edge Case Resilience**:
   - Correctly ignores empty strings `""`, preventing infinite recursive loops or zero-length matching errors.
   - Preserves original array sequence order for the returned list of concatenated words.
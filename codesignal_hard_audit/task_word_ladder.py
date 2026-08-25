"""
Solution for: word_ladder
"""

### Quality Assurance Audit Summary

The original solution implements standard Breadth-First Search (BFS), which is functionally correct $O(N \cdot L \cdot 26)$. However, for enterprise QA standards and high-throughput production environments:
1. **Search Space Efficiency:** Standard BFS expands candidate paths outward in a single direction $O(b^d)$. Standard optimization utilizes **Bidirectional BFS**, which searches simultaneously from both `beginWord` and `endWord`, dramatically reducing the search space to $O(b^{d/2})$.
2. **Memory Efficiency:** Instead of maintaining a separate `visited` set alongside `word_set`, we can mutate `word_set` in-place by removing visited nodes as they are discovered.
3. **String Slicing Optimization:** Deconstructing `word` into `prefix` and `suffix` outside the character replacement loop avoids redundant string operations.

---

### Optimized Python 3 Solution

```python
def solution(beginWord: str, endWord: str, wordList: list[str]) -> int:
    """Calculates the length of the shortest transformation sequence from `beginWord`

    to `endWord`.

    Utilizes Bidirectional Breadth-First Search (BFS) to minimize search space
    and optimize runtime performance.

    Time Complexity:
        O(N * L * 26) where N is the number of words in wordList and L is word length.
        Bidirectional BFS drastically reduces the exponent from b^d to 2 * b^(d/2).

    Space Complexity:
        O(N * L) to store the word sets and frontier layers in memory.
    """
    word_set = set(wordList)
    if endWord not in word_set:
        return 0

    # Initialize bidirectional search frontiers
    begin_set = {beginWord}
    end_set = {endWord}

    # Remove start and end words from the word set to avoid cycles
    word_set.discard(beginWord)
    word_set.discard(endWord)

    length = 1

    while begin_set and end_set:
        # Always expand the smaller frontier set to minimize branching factor
        if len(begin_set) > len(end_set):
            begin_set, end_set = end_set, begin_set

        next_set = set()
        for word in begin_set:
            for i in range(len(word)):
                prefix, suffix = word[:i], word[i + 1 :]
                for c in "abcdefghijklmnopqrstuvwxyz":
                    new_word = prefix + c + suffix

                    # Target reached from opposing direction
                    if new_word in end_set:
                        return length + 1

                    # Valid unvisited state transition
                    if new_word in word_set:
                        next_set.add(new_word)
                        word_set.remove(new_word)

        begin_set = next_set
        length += 1

    return 0
"""
Solution for: design_search_autocomplete_system
"""

Here is the optimized, clean Python 3 solution using a Trie (Prefix Tree) with cached top-3 results at each node.

### Solution Code

```python
from collections import defaultdict


class TrieNode:
    """Node structure for the prefix tree (Trie)."""
    __slots__ = ('children', 'top')

    def __init__(self):
        self.children = {}
        self.top = []

    def update(self, sentence: str, freq_map: dict) -> None:
        """
        Maintain top 3 historical hot sentences at this Trie node.
        
        Ordered by:
        1. Higher frequency first (-freq_map[s])
        2. ASCII-code smaller sentence first (s)
        """
        if sentence not in self.top:
            self.top.append(sentence)
        self.top.sort(key=lambda s: (-freq_map[s], s))
        if len(self.top) > 3:
            self.top.pop()


class AutocompleteSystem:
    def __init__(self, sentences: list[str], times: list[int]):
        """
        Initialize the system with historical sentences and their frequency counts.

        Time Complexity: O(N * L), where N is the number of sentences and L is the max sentence length.
        Space Complexity: O(N * L) for storing the Trie nodes and sentence frequency map.
        """
        self.freq = defaultdict(int)
        for sentence, time in zip(sentences, times):
            self.freq[sentence] += time

        self.root = TrieNode()
        for sentence in self.freq:
            self._add_to_trie(sentence)

        self.current_str = ""
        self.current_node = self.root

    def _add_to_trie(self, sentence: str) -> None:
        """Insert or update a sentence in the Trie and refresh top predictions along its path."""
        node = self.root
        for char in sentence:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.update(sentence, self.freq)

    def input(self, c: str) -> list[str]:
        """
        Process each input character typed by the user.

        Time Complexity:
            - O(1) per character lookup (retrieves pre-sorted top 3 directly from current node).
            - O(L) when c == '#' to index the completed sentence in the Trie.
        Space Complexity:
            - O(L) space for accumulating the current search string.
        """
        if c == '#':
            if self.current_str:
                self.freq[self.current_str] += 1
                self._add_to_trie(self.current_str)
            self.current_str = ""
            self.current_node = self.root
            return []

        self.current_str += c
        if self.current_node and c in self.current_node.children:
            self.current_node = self.current_node.children[c]
            return self.current_node.top
        else:
            self.current_node = None
            return []
```

---

### Complexity & Optimization Summary

1. **Query Performance ($O(1)$ per keypress):**
   Instead of performing a linear scan over all sentences or collecting all matched subtree nodes on every character input, each `TrieNode` caches its top 3 hot sentences. Key lookup and state transitions run in $O(1)$ time.

2. **Update Performance ($O(L)$ on `#`):**
   When a user completes a sentence with `'#'`, the system increments the sentence count and updates only the nodes along its prefix path in $O(L)$ time, where $L$ is the sentence length.

3. **Space Optimization:**
   Using `__slots__` reduces Python object memory overhead for `TrieNode` instances across enterprise-scale prefix trees.
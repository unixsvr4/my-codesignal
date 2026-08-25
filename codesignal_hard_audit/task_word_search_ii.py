"""
Solution for: word_search_ii
"""

Here is the optimized, clean Python 3 solution for the **Word Search II** task.

### Python 3 Solution

```python
class TrieNode:
    """Node structure for Trie (Prefix Tree)."""

    def __init__(self):
        self.children = {}
        self.word = None


def solution(board: list[list[str]], words: list[str]) -> list[str]:
    """Finds all words from the given list present in the 2D grid.

    Time Complexity:
        O(W * L + M * N * 3^(L - 1)), where:
        - W is the number of words,
        - L is the maximum length of a word,
        - M x N is the board dimension.
        Building the Trie takes O(W * L).
        DFS explores up to 3 directions at each step up to depth L.
        Trie pruning significantly reduces search branches in practice.

    Space Complexity:
        O(W * L + L), where:
        - O(W * L) is used by the Trie data structure.
        - O(L) is the maximum recursion stack depth for DFS.
    """
    if not board or not board[0] or not words:
        return []

    # Build the Trie
    root = TrieNode()
    for word in words:
        node = root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.word = word

    rows, cols = len(board), len(board[0])
    result = []

    def dfs(r: int, c: int, parent_node: TrieNode):
        char = board[r][c]
        if char not in parent_node.children:
            return

        curr_node = parent_node.children[char]

        # Match found
        if curr_node.word:
            result.append(curr_node.word)
            curr_node.word = None  # Avoid adding duplicates

        # Mark cell as visited
        board[r][c] = "#"

        # Explore adjacent cells (up, down, left, right)
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, curr_node)

        # Backtrack
        board[r][c] = char

        # Trie Pruning: Remove dead leaf nodes to prevent redundant searches
        if not curr_node.children:
            del parent_node.children[char]

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)

    return result
```

### Key Optimizations Added
1. **Trie Pruning (`del parent_node.children[char]`)**: When a branch of the Trie no longer leads to any remaining words, it is deleted dynamically during backtracking. This prevents subsequent grid searches from repeatedly visiting dead-end prefixes.
2. **In-place Visited Marker (`'#'`)**: Temporarily mutates the board cell during DFS traversal to track visited state without requiring additional memory for a `visited` set.
3. **Early Safeguard**: `curr_node.word = None` ensures that once a word is matched, it is removed from the search tree to prevent duplicate entries in the result.
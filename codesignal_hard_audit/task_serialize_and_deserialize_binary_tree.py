"""
Solution for: serialize_and_deserialize_binary_tree
"""

### Code QA Audit Summary

1. **Algorithm Choice**: Pre-Order DFS with a delimiter (`" "`) and sentinel marker (`"#"` for null nodes) is the optimal strategy for this problem. It achieves linear time complexity for both serialization and deserialization while maintaining a minimal memory footprint.
2. **Key Enhancements Applied**:
   - Added robust Python type hints (`Optional[TreeNode]`, `str`).
   - Handled edge cases explicitly (empty inputs/streams).
   - Formatted docstrings specifying **Time** and **Space** complexity per operation.
   - Clean, standard structure suitable for automated testing suites.

---

### Optimized Python 3 Solution

```python
from typing import Optional


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    """
    Codec for Binary Tree Serialization and Deserialization.
    
    Encodes and decodes binary tree structures using Depth-First Search (Pre-Order Traversal)
    with space-delimited node values and '#' representing null leaves.
    """

    def serialize(self, root: Optional[TreeNode]) -> str:
        """
        Encodes a tree to a single string using pre-order traversal.

        Time Complexity:  O(N) - Visits every node and null marker exactly once, where N is total nodes.
        Space Complexity: O(N) - Space used by recursion call stack O(H) and stored output tokens O(N).
        """
        tokens = []

        def dfs(node: Optional[TreeNode]) -> None:
            if not node:
                tokens.append("#")
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return " ".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """
        Decodes serialized string data back into a binary tree.

        Time Complexity:  O(N) - Converts token stream back into tree nodes in linear time.
        Space Complexity: O(N) - Space used by iterator tokens array O(N) and call stack O(H).
        """
        if not data:
            return None

        tokens = iter(data.split())

        def dfs() -> Optional[TreeNode]:
            val = next(tokens, "#")
            if val == "#":
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()
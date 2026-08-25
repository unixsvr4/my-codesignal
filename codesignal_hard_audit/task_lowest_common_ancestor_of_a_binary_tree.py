"""
Solution for: lowest_common_ancestor_of_a_binary_tree
"""

### Code Review & Audit

The reference implementation provided uses a classic post-order recursive Depth-First Search (DFS) traversal to find the Lowest Common Ancestor (LCA). 

#### Strengths:
1. **Algorithmic Correctness**: The post-order traversal correctly bubbles up non-null nodes when either `p` or `q` is encountered in subtrees.
2. **Conciseness**: The logic concisely returns `root` when both subtrees return non-null values.

#### Areas for Enhancement:
1. **Flexibility with Node Identifiers**: Depending on the platform (CodeSignal vs. LeetCode), `p` and `q` can be passed either as node references or as raw primitive values (integers). Comparing `root == p` directly will fail if `p` is an integer and `root` is a `Tree` object. Handling node attribute inspection (`value` / `val`) ensures robust execution across variable test harnesses.
2. **Type Hinting & Formatting**: Adding type annotations and detailed docstrings improves repository maintainability and adherence to enterprise standards.

---

### Optimized Python 3 Solution

```python
from typing import Optional, Any


class TreeNode:
    """Represents a node in a binary tree."""
    def __init__(self, val: Any = 0, left: 'TreeNode' = None, right: 'TreeNode' = None):
        self.val = val
        self.value = val  # CodeSignal compatibility
        self.left = left
        self.right = right


def solution(root: Optional[TreeNode], p: Any, q: Any) -> Optional[TreeNode]:
    """
    Finds the lowest common ancestor (LCA) of two given nodes in a binary tree.

    Time Complexity: O(N), where N is the total number of nodes in the binary tree.
                     In the worst case, every node in the tree is visited once.
    Space Complexity: O(H), where H is the height of the binary tree.
                      This space is consumed by the implicit call stack during DFS.
                      O(log N) for a balanced tree, O(N) for a skewed tree.

    :param root: The root node of the binary tree.
    :param p: The first node reference or node value.
    :param q: The second node reference or node value.
    :return: The lowest common ancestor node, or None if not found.
    """
    if not root:
        return None

    # Check for direct identity match or value match
    if root == p or root == q:
        return root

    node_val = getattr(root, 'value', getattr(root, 'val', None))
    if node_val is not None and (node_val == p or node_val == q):
        return root

    # Traverse left and right subtrees
    left = solution(root.left, p, q)
    right = solution(root.right, p, q)

    # If both subtrees return non-None, current root is the LCA
    if left and right:
        return root

    # Otherwise, return the non-None subtree result
    return left or right
"""
Solution for: is_tree_symmetric
"""

### Code Review & Audit

The provided logic for **Is Tree Symmetric** is functionally correct and follows standard recursion patterns for tree traversal. However, calling `is_mirror(root, root)` introduces a redundant comparison of the root node with itself (`root.value == root.value`).

We can optimize this slightly by directly comparing the left and right subtrees (`root.left` and `root.right`) after verifying the root is non-null.

---

### Optimized Python 3 Solution

```python
# Binary trees are defined with the following interface in CodeSignal:
# class Tree(object):
#   def __init__(self, x):
#     self.value = x
#     self.left = None
#     self.right = None

def solution(root):
    """
    Checks whether a binary tree is symmetric (a mirror image of itself).

    Time Complexity:
        O(N) - Where N is the total number of nodes in the binary tree.
               In the worst case, every node is visited once.

    Space Complexity:
        O(H) - Where H is the height of the tree, representing the space consumed
               by the call stack due to recursion. Worst-case is O(N) for a skewed tree,
               and O(log N) for a balanced tree.
    """
    if not root:
        return True

    def is_mirror(t1, t2):
        if not t1 and not t2:
            return True
        if not t1 or not t2:
            return False
        return (
            t1.value == t2.value
            and is_mirror(t1.left, t2.right)
            and is_mirror(t1.right, t2.left)
        )

    return is_mirror(root.left, root.right)
```
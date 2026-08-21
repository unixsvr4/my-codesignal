"""
Solution for: restore_binary_tree
"""

Here is the optimized, production-ready Python 3 solution for the **Restore Binary Tree** task.

### Optimized Solution

```python
# Definition for binary tree node in CodeSignal environment
# class Tree:
#     def __init__(self, x):
#         self.value = x
#         self.left = None
#         self.right = None

def solution(preorder, inorder):
    """
    Reconstructs a binary tree from preorder and inorder traversal arrays.

    Time Complexity: O(N)
        - Pre-building the hash map takes O(N) time.
        - Each tree node is processed exactly once in O(1) time.

    Space Complexity: O(N)
        - O(N) space for the index lookup hash map.
        - O(H) call stack space for recursion, where H is the height of the tree
          (O(N) worst-case for a skewed tree, O(log N) average for balanced tree).
    """
    if not preorder or not inorder:
        return None

    # Precompute inorder indices for O(1) position lookup
    inorder_map = {val: idx for idx, val in enumerate(inorder)}
    pre_iter = iter(preorder)

    def build_tree(in_left, in_right):
        if in_left > in_right:
            return None

        # The next item in preorder traversal is always the root of current subtree
        root_val = next(pre_iter)
        root = Tree(root_val)
        mid = inorder_map[root_val]

        # Construct left subtree before right subtree to match preorder traversal order
        root.left = build_tree(in_left, mid - 1)
        root.right = build_tree(mid + 1, in_right)

        return root

    return build_tree(0, len(inorder) - 1)
```

### Key Audit & Performance Improvements
1. **Eliminated Array Slicing ($O(N^2) \rightarrow O(N)$):** The original solution created array copies at every recursive step via `preorder[1:mid+1]`, incurring high memory and time overhead. The optimized solution uses boundary index pointers (`in_left`, `in_right`) and an iterator over `preorder`.
2. **Eliminated Linear Search ($O(N) \rightarrow O(1)$ lookup):** Using `.index()` inside recursion takes $O(N)$ time per step. Mapping values to their indices using `inorder_map` reduces position lookups to $O(1)$.
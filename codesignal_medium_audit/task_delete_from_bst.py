"""
Solution for: delete_from_bst
"""

Here is the enterprise QA code audit report and the optimized, fully compliant Python 3 solution for the **Delete From BST** task.

---

### Audit Findings on Provided Code

1. **Incorrect Replacement Strategy**: 
   The prompt's snippet replaces nodes with two children using the **minimum of the right subtree**. CodeSignal's specific BST deletion rule requires replacing any node that **has a left child** with the **maximum element of its left subtree** (regardless of whether a right child exists).
2. **Incorrect Use of `set()`**: 
   Converting `values_to_delete` to a `set` loses the sequential ordering of deletion queries and removes duplicate queries. In BST deletion, the deletion order directly impacts the resulting tree structure, and duplicate queries must be processed sequentially.

---

### Optimized Python 3 Solution

```python
def solution(root, values_to_delete):
    """
    Sequentially deletes values from a Binary Search Tree (BST) according to
    CodeSignal's standard deletion specification.

    If a node to be deleted has a left child, it is replaced by the maximum
    value in its left subtree, which is then recursively deleted from the left subtree.
    Otherwise, the node is replaced by its right child.

    Time Complexity:
        O(Q * H) where Q is the number of values to delete and H is the height
        of the tree. In the worst case (skewed tree), H = O(N). For a balanced BST,
        H = O(log N).

    Space Complexity:
        O(H) auxiliary stack space due to recursion depth during tree traversal.
    """
    def delete_node(node, key):
        if not node:
            return None

        if key < node.value:
            node.left = delete_node(node.left, key)
        elif key > node.value:
            node.right = delete_node(node.right, key)
        else:
            # Target node found
            if not node.left:
                return node.right

            # Node has a left child: replace value with maximum in left subtree
            max_node = node.left
            while max_node.right:
                max_node = max_node.right

            node.value = max_node.value
            node.left = delete_node(node.left, max_node.value)

        return node

    # Preserve deletion sequence and process queries in exact order
    for val in values_to_delete:
        root = delete_node(root, val)

    return root
```

---

### Complexity & Correctness Verification

- **Time Complexity**: $\mathcal{O}(Q \times H)$ where $Q = \text{len}(values\_to\_delete)$ and $H$ is the tree height.
- **Space Complexity**: $\mathcal{O}(H)$ call stack overhead during recursion.
- **Edge Cases Handled**:
  - `root is None` or empty tree.
  - Deleting leaf nodes, single-child nodes, and internal nodes.
  - Deleting root node (returns updated tree root).
  - Duplicate keys in `values_to_delete` processed correctly in order.
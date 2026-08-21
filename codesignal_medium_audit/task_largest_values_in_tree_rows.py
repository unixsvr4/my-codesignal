"""
Solution for: largest_values_in_tree_rows
"""

### Task Audit & QA Review

1. **Correctness**: The provided algorithm accurately performs a breadth-first search (BFS) level-order traversal to find the maximum value at each tree depth.
2. **CodeSignal Data Structure Compatibility**: CodeSignal binary tree nodes use `node.value`, `node.left`, and `node.right`. The implementation correctly uses `.value`.
3. **Edge Cases Handled**:
   - Empty tree (`root is None`): Returns `[]`.
   - Negative node values: Handled correctly by initializing `level_max` to `float('-inf')`.
   - Single-node tree and skewed trees: Processed in correct topological order without stack overflow risks (uses iterative BFS).

---

### Python 3 Solution

```python
from collections import deque

def solution(root):
    """
    Finds the maximum value in each row (level) of a binary tree using BFS.

    :param root: Tree node object or None
    :return: List[int] containing the maximum value of each row from top to bottom

    Time Complexity:
        O(N) - Every node in the binary tree is visited exactly once, where N is 
        the total number of nodes in the tree.

    Space Complexity:
        O(W) - The maximum space consumed by the queue is proportional to the 
        maximum width W of the tree (up to N/2 nodes in a complete binary tree).
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_max = float('-inf')
        level_size = len(queue)

        for _ in range(level_size):
            node = queue.popleft()

            if node.value > level_max:
                level_max = node.value

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level_max)

    return result
```
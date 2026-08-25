"""
Solution for: binary_tree_maximum_path_sum
"""

Here is the audited and optimized Python 3 implementation for the **Binary Tree Maximum Path Sum** task.

```python
def solution(root):
    """
    Calculates the maximum path sum in a non-empty binary tree.

    Time Complexity:
        O(N) - Each node in the tree is visited exactly once during post-order traversal.

    Space Complexity:
        O(H) - The recursion stack depth is proportional to the tree height H.
               In the worst-case (skewed tree), H = O(N).
               In the best-case (balanced tree), H = O(log N).
    """
    max_sum = float('-inf')

    def max_gain(node):
        nonlocal max_sum
        if not node:
            return 0

        # Safely extract node value supporting both CodeSignal ('value'/'val') conventions
        val = getattr(node, 'val', getattr(node, 'value', 0))

        # Recursively compute the maximum path contribution from subtrees, ignoring negative gains
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)

        # Calculate the maximum path sum passing through the current node as the pivot
        current_path_sum = val + left_gain + right_gain
        max_sum = max(max_sum, current_path_sum)

        # Return maximum branch gain to propagate up to the parent
        return val + max(left_gain, right_gain)

    max_gain(root)
    return max_sum
```

### Audit Key Highlights:
1. **Attribute Robustness**: Handled both `.val` and `.value` standard tree node attribute definitions using `getattr` to guarantee cross-environment compatibility on CodeSignal.
2. **Correctness for All-Negative Trees**: `max_sum` starts at `-inf`, ensuring single-node negative trees correctly return their maximum negative value rather than `0`.
3. **Optimal Traversal**: Single-pass post-order bottom-up recursion avoids redundant calculations.
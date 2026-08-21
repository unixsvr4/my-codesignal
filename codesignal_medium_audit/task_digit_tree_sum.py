"""
Solution for: digit_tree_sum
"""

### Audit & Quality Assurance Review

#### Analysis & Findings
1. **Correctness**: The provided algorithm correctly traverses the binary tree using Depth-First Search (DFS) to accumulate digits along root-to-leaf paths (`current = current * 10 + node.value`) and sums them at leaf nodes (`not node.left and not node.right`).
2. **Edge Cases**:
   - **Empty Tree (`root is None`)**: Handled properly and returns `0`.
   - **Single Node Tree**: Correctly evaluates to `node.value`.
   - **Leading Zeros in Path**: Accurately handled via integer arithmetic without requiring string conversions.
3. **Data Structure Note**: CodeSignal represents standard binary tree nodes using `node.value`, `node.left`, and `node.right`.

---

### Optimized Python 3 Solution

```python
class Tree:
    def __init__(self, x):
        self.value = x
        self.left = None
        self.right = None


def solution(root: Tree) -> int:
    """Calculates the total sum of all numbers formed by root-to-leaf paths in a binary tree.

    Time Complexity: O(N)
        Where N is the total number of nodes in the binary tree.
        Each node is visited exactly once during DFS traversal.

    Space Complexity: O(H)
        Where H is the height of the binary tree (O(log N) for balanced trees,
        O(N) in the worst case for a skewed tree) due to the recursive call stack.
    """

    def dfs(node: Tree, current_sum: int) -> int:
        if not node:
            return 0

        # Construct the number formed along the current path
        current_sum = current_sum * 10 + node.value

        # Leaf node reached: return path value
        if not node.left and not node.right:
            return current_sum

        # Sum results from both left and right subtrees
        return dfs(node.left, current_sum) + dfs(node.right, current_sum)

    return dfs(root, 0)
```
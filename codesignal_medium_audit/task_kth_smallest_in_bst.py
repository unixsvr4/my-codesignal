"""
Solution for: kth_smallest_in_bst
"""

### Code Audit & Assessment

The provided implementation uses an iterative in-order traversal with an explicit stack. This is the optimal approach for this problem because:
- **In-Order Traversal Property:** Visiting nodes of a BST in `Left -> Root -> Right` order guarantees that values are processed in strictly ascending order.
- **Early Termination:** Unlike a full recursive traversal or storing all values in an array ($O(N)$ space), this method halts as soon as the $k$-th element is reached, running in $O(H + k)$ time and using $O(H)$ memory, where $H$ is the height of the tree.

---

### Python 3 Solution

```python
# Definition for binary tree node in CodeSignal:
# class Tree(object):
#   def __init__(self, x):
#     self.value = x
#     self.left = None
#     self.right = None

def solution(root, k):
    """
    Finds the k-th smallest element in a Binary Search Tree (1-based index).

    Time Complexity: O(H + k), where H is the height of the tree.
                     In the best/average case of a balanced BST, this is O(log N + k).
                     In the worst-case (skewed tree), this takes O(N) time.
    Space Complexity: O(H) auxiliary space for the traversal stack, 
                      where H is the height of the tree (O(log N) average, O(N) worst-case).
    """
    stack = []
    current = root

    while stack or current:
        # Traverse to the leftmost node
        while current:
            stack.append(current)
            current = current.left

        # Process the node
        current = stack.pop()
        k -= 1
        if k == 0:
            return current.value

        # Move to the right subtree
        current = current.right

    return -1  # Fallback for invalid k or empty tree
```
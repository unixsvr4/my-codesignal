"""
Solution for: has_path_with_given_sum
"""

### Audit Summary & Code Review

**Task:** Has Path With Given Sum  
**Status:** Approved (with minor code formatting and docstring enhancements)

#### Review Findings:
1. **Correctness:** The recursive logic accurately handles all root-to-leaf paths. 
   - Empty trees (`root is None`) correctly return `False`.
   - Leaf nodes (`not root.left and not root.right`) correctly terminate the search and compare remaining sum to `root.value`.
   - Nodes with a single child correctly branch into the existing child because the `None` branch evaluates to `False` due to the base case, allowing short-circuit `or` logic to continue down the valid subtree.
2. **Data Structure Standard:** CodeSignal's standard `Tree` node interface defines `self.value`, `self.left`, and `self.right`. The code conforms to this standard.
3. **Performance:** The recursive approach visits each node at most once and short-circuits early upon finding a valid path.

---

### Python 3 Solution

```python
# Binary trees are defined with this interface:
# class Tree(object):
#   def __init__(self, x):
#     self.value = x
#     self.left = None
#     self.right = None

def solution(root: object, s: int) -> bool:
    """
    Determines if there exists a root-to-leaf path in a binary tree 
    whose node values sum to a given target sum `s`.

    Time Complexity: O(N)
        Where N is the total number of nodes in the binary tree. 
        In the worst case, every node is visited once.

    Space Complexity: O(H)
        Where H is the height of the binary tree, representing the maximum 
        depth of the recursion stack.
        - Worst case (skewed tree): O(N)
        - Best/Average case (balanced tree): O(log N)
    """
    if not root:
        return False
    
    # Check if current node is a leaf node
    if not root.left and not root.right:
        return root.value == s
    
    # Recurse on left and right subtrees with the reduced target sum
    remaining_sum = s - root.value
    return solution(root.left, remaining_sum) or solution(root.right, remaining_sum)
```
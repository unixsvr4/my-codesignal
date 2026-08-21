### 91. Longest Path in Tree
Given a binary tree, return the length of the longest path between any two nodes (the diameter of the tree).  
The length is measured by the number of edges.

```python
def solution(root):
    diameter = 0

    def height(node):
        nonlocal diameter
        if not node:
            return 0
        left = height(node.left)
        right = height(node.right)
        diameter = max(diameter, left + right)
        return 1 + max(left, right)

    height(root)
    return diameter
```

### 92. Graph Distances (BFS)
Given an undirected unweighted graph and a start vertex,  
return an array where the value at index `i` is the shortest distance from the start to vertex `i`.  
If a vertex is unreachable, put `-1`.

```python
from collections import deque, defaultdict

def solution(graph, start):
    n = len(graph)
    dist = [-1] * n
    dist[start] = 0
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for nei in graph[node]:
            if dist[nei] == -1:
                dist[nei] = dist[node] + 1
                queue.append(nei)
    return dist
```

### 93. Has Path With Given Sum
Given a binary tree and a target sum,  
check whether there exists a root-to-leaf path whose values sum to the target.

```python
def solution(root, s):
    if not root:
        return False
    if not root.left and not root.right:
        return root.value == s
    return (solution(root.left, s - root.value) or
            solution(root.right, s - root.value))
```

### 94. Is Tree Symmetric
Check whether a binary tree is a mirror of itself (symmetric around its center).

```python
def solution(root):
    def is_mirror(t1, t2):
        if not t1 and not t2:
            return True
        if not t1 or not t2:
            return False
        return (t1.value == t2.value and
                is_mirror(t1.left, t2.right) and
                is_mirror(t1.right, t2.left))

    return is_mirror(root, root)
```

### 95. Find Profession
Consider a family tree of professions where the root is an Engineer.  
Children alternate professions according to a fixed rule.  
Given a level and position, return the profession of that person.

```python
def solution(level, pos):
    # 1-based position
    # Every time we go left we keep the same profession, right we flip
    # Counting the number of right moves (bits set in pos-1) tells us the flips
    flips = bin(pos - 1).count('1')
    return "Engineer" if flips % 2 == 0 else "Doctor"
```

### 96. Kth Smallest in BST
Given a Binary Search Tree and an integer `k`,  
return the k-th smallest value in the tree (1-based).

```python
def solution(root, k):
    stack = []
    current = root

    while True:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        k -= 1
        if k == 0:
            return current.value
        current = current.right
```

### 97. Is Subtree
Check whether one binary tree is a subtree of another binary tree.

```python
def solution(t1, t2):
    if not t2:
        return True
    if not t1:
        return False

    def is_same(a, b):
        if not a and not b:
            return True
        if not a or not b:
            return False
        return (a.value == b.value and
                is_same(a.left, b.left) and
                is_same(a.right, b.right))

    return (is_same(t1, t2) or
            solution(t1.left, t2) or
            solution(t1.right, t2))
```

### 98. Restore Binary Tree
Given the preorder and inorder traversals of a binary tree (with unique values),  
reconstruct the tree and return its root.

```python
def solution(preorder, inorder):
    if not preorder or not inorder:
        return None

    root_val = preorder[0]
    root = Tree(root_val)          # assuming Tree node class
    mid = inorder.index(root_val)

    root.left = solution(preorder[1:mid+1], inorder[:mid])
    root.right = solution(preorder[mid+1:], inorder[mid+1:])
    return root
```

### 99. Find Substrings
Given a list of words and a list of parts (substrings),  
return a new list of words where each word is surrounded by square brackets  
`[]` around the first occurrence of any part that appears in it.  
If multiple parts match, choose the longest one; if still tied, choose the leftmost.

```python
def solution(words, parts):
    parts = set(parts)
    max_len = max(len(p) for p in parts) if parts else 0
    result = []

    for word in words:
        best = None
        best_len = 0
        best_pos = len(word)

        for length in range(max_len, 0, -1):
            for i in range(len(word) - length + 1):
                substr = word[i:i+length]
                if substr in parts:
                    if length > best_len or (length == best_len and i < best_pos):
                        best = substr
                        best_len = length
                        best_pos = i
            if best:
                break

        if best:
            i = best_pos
            word = word[:i] + '[' + best + ']' + word[i+best_len:]
        result.append(word)

    return result
```

### 100. Delete From BST
Given a Binary Search Tree and a list of values to delete,  
delete all those values from the tree and return the new root.

```python
def solution(root, values_to_delete):
    to_delete = set(values_to_delete)

    def delete_node(node, key):
        if not node:
            return None
        if key < node.value:
            node.left = delete_node(node.left, key)
        elif key > node.value:
            node.right = delete_node(node.right, key)
        else:
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            # both children exist – replace with min of right subtree
            min_node = node.right
            while min_node.left:
                min_node = min_node.left
            node.value = min_node.value
            node.right = delete_node(node.right, min_node.value)
        return node

    for val in to_delete:
        root = delete_node(root, val)
    return root
```

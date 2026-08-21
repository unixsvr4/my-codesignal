### 76. Possible Sums
You have coins of certain values and limited quantities.  
Return how many different positive sums you can obtain by choosing any number of each coin (including zero).

```python
def solution(coins, quantity):
    possible = {0}
    for coin, qty in zip(coins, quantity):
        new_sums = set()
        for s in possible:
            for i in range(1, qty + 1):
                new_sums.add(s + coin * i)
        possible |= new_sums
    return len(possible) - 1  # exclude 0
```

### 77. Swap Lex Order
You are given a string and a list of pairs of indices that are allowed to be swapped any number of times.  
Return the lexicographically largest string you can obtain.

```python
from collections import defaultdict

def solution(str_, pairs):
    n = len(str_)
    parent = list(range(n))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        parent[find(x)] = find(y)

    for a, b in pairs:
        union(a - 1, b - 1)          # 1-based to 0-based

    groups = defaultdict(list)
    for i in range(n):
        groups[find(i)].append(i)

    res = list(str_)
    for indices in groups.values():
        chars = sorted([res[i] for i in indices], reverse=True)
        for idx, char in zip(sorted(indices), chars):
            res[idx] = char

    return ''.join(res)
```

### 78. Sum of Two
Given two arrays `a` and `b` and a target `v`,  
check whether there exist one element from `a` and one element from `b` that sum to `v`.

```python
def solution(a, b, v):
    set_b = set(b)
    return any(v - x in set_b for x in a)
```

### 79. Sorting the Sentence
A sentence is a string of words separated by spaces, where each word ends with a digit indicating its position (1-based).  
Reconstruct the original sentence by sorting the words according to the digits and removing the digits.

```python
def solution(s):
    words = s.split()
    ordered = [''] * len(words)
    for word in words:
        pos = int(word[-1]) - 1
        ordered[pos] = word[:-1]
    return ' '.join(ordered)
```

### 80. Maximum Number of Balloons
Given a string of characters, return the maximum number of times you can form the word `"balloon"` using the letters from the string (each letter can be used only once).

```python
from collections import Counter

def solution(text):
    count = Counter(text)
    return min(count['b'], count['a'], count['l'] // 2, count['o'] // 2, count['n'])
```

### 81. Kth Largest Element
Find the k-th largest element in an unsorted array (1-based, k = 1 means the largest element).

```python
import heapq

def solution(nums, k):
    return heapq.nlargest(k, nums)[-1]
```

### 82. Simplify Path
Given an absolute Unix-style path, simplify it (resolve `".."` and `"."` and remove extra slashes).

```python
def solution(path):
    stack = []
    for part in path.split('/'):
        if part == '' or part == '.':
            continue
        if part == '..':
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return '/' + '/'.join(stack)
```

### 83. Decode String
Given an encoded string (e.g. `"3[a2[c]]"`), decode it.  
The encoding rule is: `k[encoded_string]` means the `encoded_string` is repeated `k` times.

```python
def solution(s):
    stack = []
    curr_str = ''
    curr_num = 0

    for c in s:
        if c.isdigit():
            curr_num = curr_num * 10 + int(c)
        elif c == '[':
            stack.append((curr_str, curr_num))
            curr_str = ''
            curr_num = 0
        elif c == ']':
            prev_str, num = stack.pop()
            curr_str = prev_str + curr_str * num
        else:
            curr_str += c

    return curr_str
```

### 84. Next Larger
For each element in the array, find the next larger element to its right.  
If none exists, put `-1`.

```python
def solution(a):
    n = len(a)
    result = [-1] * n
    stack = []  # indices

    for i in range(n):
        while stack and a[stack[-1]] < a[i]:
            result[stack.pop()] = a[i]
        stack.append(i)

    return result
```

### 85. Minimum On Stack
Implement a stack that supports the usual operations and also returns the current minimum element in O(1).

```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, x):
        self.stack.append(x)
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)

    def pop(self):
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    def getMin(self):
        return self.min_stack[-1]
```

### 86. Count Clouds
Given a 2D grid of `'1'` (cloud) and `'0'` (sky), count how many separate clouds there are  
(connected 4-directionally).

```python
def solution(skyMap):
    if not skyMap:
        return 0
    rows, cols = len(skyMap), len(skyMap[0])
    visited = [[False] * cols for _ in range(rows)]

    def dfs(i, j):
        if (i < 0 or i >= rows or j < 0 or j >= cols or
            visited[i][j] or skyMap[i][j] == '0'):
            return
        visited[i][j] = True
        dfs(i+1, j)
        dfs(i-1, j)
        dfs(i, j+1)
        dfs(i, j-1)

    clouds = 0
    for i in range(rows):
        for j in range(cols):
            if skyMap[i][j] == '1' and not visited[i][j]:
                dfs(i, j)
                clouds += 1
    return clouds
```

### 87. Nearest Greater
For each element, find the nearest greater element to its left **or** right (the closer one; if tie prefer left).  
Return the indices of those nearest greater elements (or `-1` if none).

```python
def solution(a):
    n = len(a)
    result = [-1] * n
    stack = []

    # Next greater to the right
    right = [-1] * n
    for i in range(n):
        while stack and a[stack[-1]] < a[i]:
            right[stack.pop()] = i
        stack.append(i)

    # Next greater to the left
    left = [-1] * n
    stack = []
    for i in range(n-1, -1, -1):
        while stack and a[stack[-1]] < a[i]:
            left[stack.pop()] = i
        stack.append(i)

    for i in range(n):
        l, r = left[i], right[i]
        if l == -1 and r == -1:
            result[i] = -1
        elif l == -1:
            result[i] = r
        elif r == -1:
            result[i] = l
        else:
            result[i] = l if i - l <= r - i else r

    return result
```

### 88. Traverse Tree (Level Order)
Given a binary tree, return the values of its nodes level by level (left to right).

```python
from collections import deque

def solution(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result
```

### 89. Largest Values in Tree Rows
Return the largest value in each row of a binary tree.

```python
from collections import deque

def solution(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_max = float('-inf')
        for _ in range(len(queue)):
            node = queue.popleft()
            level_max = max(level_max, node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level_max)
    return result
```

### 90. Digit Tree Sum
A binary tree where each path from root to leaf forms a number.  
Return the sum of all numbers formed by root-to-leaf paths.

```python
def solution(root):
    def dfs(node, current):
        if not node:
            return 0
        current = current * 10 + node.value
        if not node.left and not node.right:
            return current
        return dfs(node.left, current) + dfs(node.right, current)

    return dfs(root, 0)
```

### 16. Binary Tree Maximum Path Sum
Given a non-empty binary tree, find the maximum path sum.  
A path is defined as any sequence of nodes from some starting node to any node in the tree along the parent-child connections. The path must contain at least one node and does not need to go through the root.

```python
def solution(root):
    max_sum = float('-inf')

    def max_gain(node):
        nonlocal max_sum
        if not node:
            return 0
        left = max(max_gain(node.left), 0)
        right = max(max_gain(node.right), 0)
        max_sum = max(max_sum, node.val + left + right)
        return node.val + max(left, right)

    max_gain(root)
    return max_sum
```

### 17. Serialize and Deserialize Binary Tree
Design an algorithm to serialize and deserialize a binary tree.  
There is no restriction on how your serialization/deserialization algorithm should work.

```python
class Codec:
    def serialize(self, root):
        def dfs(node):
            if not node:
                vals.append('#')
                return
            vals.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        vals = []
        dfs(root)
        return ' '.join(vals)

    def deserialize(self, data):
        def dfs():
            val = next(vals)
            if val == '#':
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node
        vals = iter(data.split())
        return dfs()
```

### 18. Lowest Common Ancestor of a Binary Tree
Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.

```python
def solution(root, p, q):
    if not root or root == p or root == q:
        return root
    left = solution(root.left, p, q)
    right = solution(root.right, p, q)
    if left and right:
        return root
    return left or right
```

### 19. Course Schedule II (Topological Sort)
There are a total of `numCourses` courses labeled from `0` to `numCourses - 1`.  
You are given an array `prerequisites` where `prerequisites[i] = [ai, bi]` indicates that you must take course `bi` first if you want to take course `ai`.  
Return the ordering of courses you should take to finish all courses. If there are many valid answers, return any of them. If it is impossible, return an empty array.

```python
from collections import defaultdict, deque

def solution(numCourses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * numCourses
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1

    queue = deque([i for i in range(numCourses) if indegree[i] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for nei in graph[node]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                queue.append(nei)

    return order if len(order) == numCourses else []
```

### 20. Network Delay Time (Dijkstra)
You are given a network of `n` nodes, labeled from `1` to `n`.  
You are also given `times`, a list of travel times as directed edges `times[i] = (ui, vi, wi)`, where `ui` is the source node, `vi` is the target node, and `wi` is the time it takes for a signal to travel from source to target.  
We will send a signal from a given node `k`. Return the minimum time it takes for all the `n` nodes to receive the signal. If it is impossible, return `-1`.

```python
import heapq
from collections import defaultdict

def solution(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {i: float('inf') for i in range(1, n+1)}
    dist[k] = 0
    pq = [(0, k)]

    while pq:
        d, node = heapq.heappop(pq)
        if d > dist[node]:
            continue
        for nei, w in graph[node]:
            if dist[nei] > d + w:
                dist[nei] = d + w
                heapq.heappush(pq, (dist[nei], nei))

    max_dist = max(dist.values())
    return max_dist if max_dist < float('inf') else -1
```

### 21. Cheapest Flights Within K Stops
There are `n` cities connected by some number of flights.  
You are given an array `flights` where `flights[i] = [fromi, toi, pricei]`.  
Find the cheapest price from `src` to `dst` with at most `k` stops. If there is no such route, return `-1`.

```python
import heapq
from collections import defaultdict

def solution(n, flights, src, dst, k):
    graph = defaultdict(list)
    for u, v, w in flights:
        graph[u].append((v, w))

    # (cost, node, stops)
    pq = [(0, src, 0)]
    visited = {}

    while pq:
        cost, node, stops = heapq.heappop(pq)
        if node == dst:
            return cost
        if stops > k:
            continue
        if node in visited and visited[node] <= stops:
            continue
        visited[node] = stops

        for nei, price in graph[node]:
            heapq.heappush(pq, (cost + price, nei, stops + 1))

    return -1
```

### 22. Word Ladder
Given two words `beginWord` and `endWord`, and a dictionary `wordList`,  
return the number of words in the shortest transformation sequence from `beginWord` to `endWord`, or `0` if no such sequence exists.  
Each transformed word must exist in the word list, and only one letter can be changed at a time.

```python
from collections import deque

def solution(beginWord, endWord, wordList):
    word_set = set(wordList)
    if endWord not in word_set:
        return 0

    queue = deque([(beginWord, 1)])
    visited = {beginWord}

    while queue:
        word, length = queue.popleft()
        if word == endWord:
            return length
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                if new_word in word_set and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))
    return 0
```

### 23. Alien Dictionary
There is a new alien language that uses the English alphabet.  
However, the order among letters is unknown to you.  
You are given a list of words from the alien language’s dictionary, sorted lexicographically by the rules of this new language.  
Return the smallest in lexicographical order of the alien language’s alphabet. If the order is invalid, return an empty string.

```python
from collections import defaultdict, deque

def solution(words):
    graph = defaultdict(set)
    indegree = {c: 0 for word in words for c in word}

    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i+1]
        min_len = min(len(w1), len(w2))
        if w1[:min_len] == w2[:min_len] and len(w1) > len(w2):
            return ""
        for j in range(min_len):
            if w1[j] != w2[j]:
                if w2[j] not in graph[w1[j]]:
                    graph[w1[j]].add(w2[j])
                    indegree[w2[j]] += 1
                break

    queue = deque([c for c in indegree if indegree[c] == 0])
    order = []

    while queue:
        c = queue.popleft()
        order.append(c)
        for nei in graph[c]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                queue.append(nei)

    return ''.join(order) if len(order) == len(indegree) else ""
```

### 24. Critical Connections in a Network (Tarjan / Bridges)
There are `n` servers numbered from `0` to `n-1` connected by undirected server-to-server connections forming a network.  
A critical connection is a connection that, if removed, will make some servers unable to reach some other server.  
Return all critical connections in the network in any order.

```python
from collections import defaultdict

def solution(n, connections):
    graph = defaultdict(list)
    for u, v in connections:
        graph[u].append(v)
        graph[v].append(u)

    disc = [-1] * n
    low = [-1] * n
    time = 0
    bridges = []

    def dfs(node, parent):
        nonlocal time
        disc[node] = low[node] = time
        time += 1
        for nei in graph[node]:
            if nei == parent:
                continue
            if disc[nei] == -1:
                dfs(nei, node)
                low[node] = min(low[node], low[nei])
                if low[nei] > disc[node]:
                    bridges.append([node, nei])
            else:
                low[node] = min(low[node], disc[nei])

    for i in range(n):
        if disc[i] == -1:
            dfs(i, -1)
    return bridges
```

### 25. Number of Islands II (Online / Union-Find)
You are given an empty grid of size `m x n` and a list of positions to add land.  
After each addition, return the number of islands currently on the grid.

```python
def solution(m, n, positions):
    parent = {}
    rank = {}
    count = 0
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        nonlocal count
        px, py = find(x), find(y)
        if px == py:
            return
        if rank[px] < rank[py]:
            parent[px] = py
        elif rank[px] > rank[py]:
            parent[py] = px
        else:
            parent[py] = px
            rank[px] += 1
        count -= 1

    result = []
    land = set()

    for r, c in positions:
        if (r, c) in land:
            result.append(count)
            continue
        land.add((r, c))
        parent[(r, c)] = (r, c)
        rank[(r, c)] = 0
        count += 1

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (nr, nc) in land:
                union((r, c), (nr, nc))

        result.append(count)
    return result
```

### 26. Longest Consecutive Sequence
Given an unsorted array of integers, return the length of the longest consecutive elements sequence.  
You must write an algorithm that runs in O(n) time.

```python
def solution(nums):
    num_set = set(nums)
    longest = 0
    for num in num_set:
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)
    return longest
```

### 27. Maximum Product Subarray
Given an integer array `nums`, find a contiguous non-empty subarray within the array that has the largest product, and return the product.

```python
def solution(nums):
    if not nums:
        return 0
    max_so_far = min_so_far = result = nums[0]
    for num in nums[1:]:
        candidates = (num, max_so_far * num, min_so_far * num)
        max_so_far = max(candidates)
        min_so_far = min(candidates)
        result = max(result, max_so_far)
    return result
```

### 28. Burst Balloons
You are given `n` balloons, indexed from `0` to `n-1`. Each balloon is painted with a number on it represented by an array `nums`.  
You are asked to burst all the balloons. If you burst the `i`-th balloon, you will get `nums[i-1] * nums[i] * nums[i+1]` coins.  
Return the maximum coins you can collect by bursting the balloons wisely.

```python
def solution(nums):
    nums = [1] + nums + [1]
    n = len(nums)
    dp = [[0] * n for _ in range(n)]

    for length in range(1, n-1):
        for left in range(n - length - 1):
            right = left + length + 1
            for i in range(left + 1, right):
                dp[left][right] = max(
                    dp[left][right],
                    nums[left] * nums[i] * nums[right] + dp[left][i] + dp[i][right]
                )
    return dp[0][n-1]
```

### 29. Regular Expression Matching
Given an input string `s` and a pattern `p`, implement regular expression matching with support for `'.'` and `'*'`.  
`'.'` matches any single character. `'*'` matches zero or more of the preceding element.

```python
def solution(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True

    for j in range(2, n + 1):
        if p[j-1] == '*':
            dp[0][j] = dp[0][j-2]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j-1] == '*':
                dp[i][j] = dp[i][j-2] or (dp[i-1][j] and (s[i-1] == p[j-2] or p[j-2] == '.'))
            else:
                dp[i][j] = dp[i-1][j-1] and (s[i-1] == p[j-1] or p[j-1] == '.')
    return dp[m][n]
```

### 30. Wildcard Matching
Given an input string `s` and a pattern `p`, implement wildcard pattern matching with support for `'?'` and `'*'`.  
`'?'` matches any single character. `'*'` matches any sequence of characters (including the empty sequence).

```python
def solution(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True

    for j in range(1, n + 1):
        if p[j-1] == '*':
            dp[0][j] = dp[0][j-1]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j-1] == '*':
                dp[i][j] = dp[i][j-1] or dp[i-1][j]
            elif p[j-1] == '?' or s[i-1] == p[j-1]:
                dp[i][j] = dp[i-1][j-1]
    return dp[m][n]
```

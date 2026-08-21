### 61. Longest Valid Parentheses
Given a string containing just the characters `'('` and `')'`,  
return the length of the longest valid (well-formed) parentheses substring.

```python
def solution(s):
    stack = [-1]
    max_len = 0
    for i, c in enumerate(s):
        if c == '(':
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)
            else:
                max_len = max(max_len, i - stack[-1])
    return max_len
```

### 62. Maximal Square
Given a binary matrix filled with `0`s and `1`s,  
find the largest square containing only `1`s and return its area.

```python
def solution(matrix):
    if not matrix:
        return 0
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_side = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if matrix[i-1][j-1] == '1':
                dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])
    return max_side * max_side
```

### 63. Dungeon Game
The demons have captured the princess and imprisoned her in the bottom-right corner of a dungeon.  
The dungeon consists of `m x n` rooms.  
You start with some initial health points and want to reach the princess.  
A room may contain a magic orb that increases or decreases your health.  
Return the minimum initial health required to rescue the princess.

```python
def solution(dungeon):
    m, n = len(dungeon), len(dungeon[0])
    dp = [[float('inf')] * (n + 1) for _ in range(m + 1)]
    dp[m][n-1] = dp[m-1][n] = 1

    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            need = min(dp[i+1][j], dp[i][j+1]) - dungeon[i][j]
            dp[i][j] = max(1, need)
    return dp[0][0]
```

### 64. Best Time to Buy and Sell Stock IV
You are given an integer array `prices` where `prices[i]` is the price of a given stock on the `i`-th day, and an integer `k`.  
Find the maximum profit you can achieve. You may complete at most `k` transactions.

```python
def solution(k, prices):
    if not prices or k == 0:
        return 0
    n = len(prices)
    if k >= n // 2:  # unlimited transactions
        return sum(max(prices[i+1] - prices[i], 0) for i in range(n-1))

    dp = [[0] * n for _ in range(k + 1)]
    for t in range(1, k + 1):
        max_diff = -prices[0]
        for d in range(1, n):
            dp[t][d] = max(dp[t][d-1], prices[d] + max_diff)
            max_diff = max(max_diff, dp[t-1][d] - prices[d])
    return dp[k][n-1]
```

### 65. Best Time to Buy and Sell Stock with Cooldown
You are given an array `prices` where `prices[i]` is the price of a given stock on the `i`-th day.  
Find the maximum profit you can achieve with the following restrictions:  
- After you sell your stock, you cannot buy stock on the next day (cooldown of 1 day).

```python
def solution(prices):
    if not prices:
        return 0
    n = len(prices)
    hold = [0] * n
    sold = [0] * n
    rest = [0] * n

    hold[0] = -prices[0]
    for i in range(1, n):
        hold[i] = max(hold[i-1], rest[i-1] - prices[i])
        sold[i] = hold[i-1] + prices[i]
        rest[i] = max(rest[i-1], sold[i-1])
    return max(sold[-1], rest[-1])
```

### 66. Best Time to Buy and Sell Stock with Transaction Fee
You are given an array `prices` where `prices[i]` is the price of a given stock on the `i`-th day, and an integer `fee` representing a transaction fee.  
Find the maximum profit you can achieve. You may complete as many transactions as you like, but you need to pay the transaction fee for each transaction.

```python
def solution(prices, fee):
    cash = 0
    hold = -prices[0]
    for price in prices[1:]:
        cash = max(cash, hold + price - fee)
        hold = max(hold, cash - price)
    return cash
```

### 67. Maximum Length of Repeated Subarray
Given two integer arrays `nums1` and `nums2`, return the maximum length of a subarray that appears in both arrays.

```python
def solution(nums1, nums2):
    m, n = len(nums1), len(nums2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_len = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if nums1[i-1] == nums2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                max_len = max(max_len, dp[i][j])
    return max_len
```

### 68. Number of Longest Increasing Subsequence
Given an integer array `nums`, return the number of longest increasing subsequences.  
Notice that the sequence has to be strictly increasing.

```python
def solution(nums):
    n = len(nums)
    lengths = [1] * n
    counts = [1] * n

    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if lengths[j] + 1 > lengths[i]:
                    lengths[i] = lengths[j] + 1
                    counts[i] = counts[j]
                elif lengths[j] + 1 == lengths[i]:
                    counts[i] += counts[j]

    max_len = max(lengths)
    return sum(c for l, c in zip(lengths, counts) if l == max_len)
```

### 69. Longest Increasing Path in a Matrix
Given an `m x n` integers matrix, return the length of the longest increasing path in `matrix`.  
From each cell, you can either move in four directions: left, right, up, or down. You may not move diagonally or outside the boundary.

```python
def solution(matrix):
    if not matrix:
        return 0
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * n for _ in range(m)]
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    def dfs(i, j):
        if dp[i][j]:
            return dp[i][j]
        max_len = 1
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and matrix[ni][nj] > matrix[i][j]:
                max_len = max(max_len, 1 + dfs(ni, nj))
        dp[i][j] = max_len
        return max_len

    return max(dfs(i, j) for i in range(m) for j in range(n))
```

### 70. Cherry Pickup
You are given an `n x n` grid representing a field of cherries.  
You start at `(0, 0)` and want to reach `(n-1, n-1)` and then return to `(0, 0)`.  
You can only move right or down on the way to the bottom-right, and left or up on the way back.  
Return the maximum number of cherries you can collect.

```python
def solution(grid):
    n = len(grid)
    memo = {}

    def dp(r1, c1, r2):
        c2 = r1 + c1 - r2
        if (r1, c1, r2) in memo:
            return memo[(r1, c1, r2)]
        if (r1 >= n or c1 >= n or r2 >= n or c2 >= n or
            grid[r1][c1] == -1 or grid[r2][c2] == -1):
            return float('-inf')
        if r1 == c1 == n-1:
            return grid[r1][c1]

        cherries = grid[r1][c1]
        if (r1, c1) != (r2, c2):
            cherries += grid[r2][c2]

        cherries += max(
            dp(r1+1, c1, r2+1), dp(r1+1, c1, r2),
            dp(r1, c1+1, r2+1), dp(r1, c1+1, r2)
        )
        memo[(r1, c1, r2)] = cherries
        return cherries

    result = dp(0, 0, 0)
    return max(0, result)
```

### 71. Shortest Path in a Grid with Obstacles Elimination
You are given an `m x n` integer matrix `grid` where each cell is either `0` (empty) or `1` (obstacle).  
You can eliminate at most `k` obstacles.  
Return the minimum number of steps to walk from the upper-left corner to the lower-right corner.  
If it is not possible, return `-1`.

```python
from collections import deque

def solution(grid, k):
    m, n = len(grid), len(grid[0])
    queue = deque([(0, 0, 0, k)])  # row, col, steps, remaining eliminations
    visited = set([(0, 0, k)])

    while queue:
        r, c, steps, elim = queue.popleft()
        if r == m-1 and c == n-1:
            return steps
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                new_elim = elim - grid[nr][nc]
                if new_elim >= 0 and (nr, nc, new_elim) not in visited:
                    visited.add((nr, nc, new_elim))
                    queue.append((nr, nc, steps + 1, new_elim))
    return -1
```

### 72. Shortest Path Visiting All Nodes
You have an undirected, connected graph of `n` nodes labeled from `0` to `n-1`.  
You are given an array `graph` where `graph[i]` is a list of all the nodes connected with node `i` by an edge.  
Return the length of the shortest path that visits every node. You may start and stop at any node, and you may revisit nodes and reuse edges.

```python
from collections import deque

def solution(graph):
    n = len(graph)
    target = (1 << n) - 1
    queue = deque([(i, 1 << i, 0) for i in range(n)])  # node, mask, dist
    visited = set((i, 1 << i) for i in range(n))

    while queue:
        node, mask, dist = queue.popleft()
        if mask == target:
            return dist
        for nei in graph[node]:
            new_mask = mask | (1 << nei)
            if (nei, new_mask) not in visited:
                visited.add((nei, new_mask))
                queue.append((nei, new_mask, dist + 1))
    return -1
```

### 73. Minimum Cost to Make at Least One Valid Path in a Grid
Given an `m x n` grid. Each cell has a sign pointing to the next cell you should visit if you are currently in this cell.  
The cost of a path is the number of times you change direction.  
Return the minimum cost to make a valid path from `(0, 0)` to `(m-1, n-1)`.

```python
from collections import deque

def solution(grid):
    m, n = len(grid), len(grid[0])
    directions = [(0,1),(0,-1),(1,0),(-1,0)]  # 1,2,3,4
    dist = [[float('inf')] * n for _ in range(m)]
    dist[0][0] = 0
    dq = deque([(0, 0)])

    while dq:
        r, c = dq.popleft()
        for i, (dr, dc) in enumerate(directions, 1):
            nr, nc = r + dr, c + dc
            cost = 0 if grid[r][c] == i else 1
            if 0 <= nr < m and 0 <= nc < n and dist[r][c] + cost < dist[nr][nc]:
                dist[nr][nc] = dist[r][c] + cost
                if cost == 0:
                    dq.appendleft((nr, nc))
                else:
                    dq.append((nr, nc))
    return dist[m-1][n-1]
```

### 74. Swim in Rising Water
On an `n x n` grid, each square grid[i][j] represents the elevation at that point `(i, j)`.  
You start at the top-left square and want to reach the bottom-right square.  
You can swim from a square to another 4-directionally adjacent square if and only if the elevation of both squares individually are at most `t`.  
You can swim infinite distance in zero time. Of course, you must stay within the boundaries of the grid during your swim.  
Return the least time until you can reach the bottom-right square.

```python
import heapq

def solution(grid):
    n = len(grid)
    pq = [(grid[0][0], 0, 0)]  # time, row, col
    visited = set([(0, 0)])

    while pq:
        t, r, c = heapq.heappop(pq)
        if r == n-1 and c == n-1:
            return t
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                visited.add((nr, nc))
                heapq.heappush(pq, (max(t, grid[nr][nc]), nr, nc))
    return -1
```

### 75. Path with Maximum Probability
You are given an undirected weighted graph of `n` nodes (0-indexed), represented by an edge list where `edges[i] = [a, b]` is an undirected edge connecting the nodes `a` and `b` with a probability of success of traversing that edge `succProb[i]`.  
Given two nodes `start` and `end`, find the path with the maximum probability of success to go from `start` to `end` and return its success probability.

```python
import heapq
from collections import defaultdict

def solution(n, edges, succProb, start, end):
    graph = defaultdict(list)
    for (a, b), p in zip(edges, succProb):
        graph[a].append((b, p))
        graph[b].append((a, p))

    pq = [(-1.0, start)]  # max-heap by probability
    prob = [0.0] * n
    prob[start] = 1.0

    while pq:
        p, node = heapq.heappop(pq)
        p = -p
        if node == end:
            return p
        for nei, edge_p in graph[node]:
            new_p = p * edge_p
            if new_p > prob[nei]:
                prob[nei] = new_p
                heapq.heappush(pq, (-new_p, nei))
    return 0.0
```

### 76. Concatenated Words
Given an array of strings `words` (without duplicates), return all the concatenated words in the given list of words.  
A concatenated word is defined as a string that is comprised entirely of at least two shorter words in the given array.

```python
def solution(words):
    word_set = set(words)
    memo = {}

    def can_form(word):
        if word in memo:
            return memo[word]
        for i in range(1, len(word)):
            prefix, suffix = word[:i], word[i:]
            if prefix in word_set and (suffix in word_set or can_form(suffix)):
                memo[word] = True
                return True
        memo[word] = False
        return False

    return [w for w in words if can_form(w)]
```

### 77. Word Search II
Given an `m x n` board of characters and a list of strings `words`, return all words on the board.  
Each word must be constructed from letters of sequentially adjacent cells (horizontal or vertical). The same letter cell may not be used more than once in a word.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

def solution(board, words):
    root = TrieNode()
    for word in words:
        node = root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.word = word

    rows, cols = len(board), len(board[0])
    result = []

    def dfs(r, c, node):
        char = board[r][c]
        if char not in node.children:
            return
        next_node = node.children[char]
        if next_node.word:
            result.append(next_node.word)
            next_node.word = None  # avoid duplicates

        board[r][c] = '#'
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                dfs(nr, nc, next_node)
        board[r][c] = char

        if not next_node.children:
            del node.children[char]

    for i in range(rows):
        for j in range(cols):
            dfs(i, j, root)
    return result
```

### 78. Design Search Autocomplete System
Design a search autocomplete system for a search engine. Users may input a sentence (at least one word and end with a special character `'#'`).  
For each character they type (excluding `'#'`), return the top 3 historical hot sentences that have the same prefix as the part of the sentence already typed.

```python
from collections import defaultdict
import heapq

class AutocompleteSystem:
    def __init__(self, sentences, times):
        self.freq = defaultdict(int)
        for s, t in zip(sentences, times):
            self.freq[s] += t
        self.current = ""

    def input(self, c):
        if c == '#':
            self.freq[self.current] += 1
            self.current = ""
            return []
        self.current += c
        candidates = []
        for sentence, count in self.freq.items():
            if sentence.startswith(self.current):
                candidates.append((-count, sentence))
        candidates.sort()
        return [s for _, s in candidates[:3]]
```

### 79. Reconstruct Itinerary
You are given a list of airline `tickets` where `tickets[i] = [fromi, toi]` represent the departure and the arrival airports of one flight.  
Reconstruct the itinerary in order and return it. All of the tickets belong to a man who departs from `"JFK"`.  
If there are multiple valid itineraries, return the itinerary that has the smallest lexical order when read as a single string.

```python
from collections import defaultdict

def solution(tickets):
    graph = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
        graph[src].append(dst)

    route = []
    def dfs(airport):
        while graph[airport]:
            dfs(graph[airport].pop())
        route.append(airport)

    dfs("JFK")
    return route[::-1]
```

### 80. Cracking the Safe
There is a box protected by a password of `n` digits where each digit can be in the range `[0, k)`.  
While entering a password, the last `n` digits entered will automatically be matched against the correct password.  
Return any string of minimum length that is guaranteed to open the box after the entire string is typed.

```python
def solution(n, k):
    total = k ** n
    seen = set()
    result = []

    def dfs(node):
        for x in range(k):
            nei = node + str(x)
            if nei not in seen:
                seen.add(nei)
                dfs(nei[1:])
                result.append(str(x))

    dfs("0" * (n - 1))
    return "0" * (n - 1) + "".join(result)
```

### 81. Parallel Courses II
You are given an integer `n`, which indicates that there are `n` courses labeled from `1` to `n`.  
You are also given an array `relations` where `relations[i] = [prevCoursei, nextCoursei]`.  
In one semester, you can take at most `k` courses as long as you have taken all the prerequisite courses for the courses you are taking.  
Return the minimum number of semesters needed to take all courses.

```python
from functools import cache

def solution(n, relations, k):
    prereq = [0] * n
    for prev, nxt in relations:
        prereq[nxt - 1] |= 1 << (prev - 1)

    @cache
    def dp(mask):
        if mask == (1 << n) - 1:
            return 0
        available = []
        for i in range(n):
            if (mask & (1 << i)) == 0 and (mask & prereq[i]) == prereq[i]:
                available.append(i)
        # try all subsets of available courses of size <= k
        min_sem = float('inf')
        def choose(start, chosen):
            nonlocal min_sem
            if len(chosen) > 0:
                new_mask = mask
                for c in chosen:
                    new_mask |= 1 << c
                min_sem = min(min_sem, 1 + dp(new_mask))
            if len(chosen) == k:
                return
            for i in range(start, len(available)):
                choose(i + 1, chosen + [available[i]])

        choose(0, [])
        return min_sem

    return dp(0)
```

### 82. Minimum Cost to Connect All Points
You are given an array `points` representing integer coordinates of some points on a 2D-plane, where `points[i] = [xi, yi]`.  
The cost of connecting two points `[xi, yi]` and `[xj, yj]` is the Manhattan distance between them: `|xi - xj| + |yi - yj|`.  
Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.

```python
import heapq

def solution(points):
    n = len(points)
    if n <= 1:
        return 0
    dist = lambda i, j: abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])

    visited = [False] * n
    min_dist = [float('inf')] * n
    min_dist[0] = 0
    pq = [(0, 0)]  # cost, node
    total = 0

    while pq:
        cost, u = heapq.heappop(pq)
        if visited[u]:
            continue
        visited[u] = True
        total += cost
        for v in range(n):
            if not visited[v]:
                d = dist(u, v)
                if d < min_dist[v]:
                    min_dist[v] = d
                    heapq.heappush(pq, (d, v))
    return total
```

### 83. Optimize Water Distribution in a Village
There are `n` houses in a village. You want to supply water to all houses by building wells and laying pipes.  
You are given integers `n`, `wells` where `wells[i]` is the cost to build a well in house `i+1`, and `pipes` where `pipes[j] = [house1j, house2j, costj]`.  
Return the minimum total cost to supply water to all houses.

```python
import heapq
from collections import defaultdict

def solution(n, wells, pipes):
    graph = defaultdict(list)
    for u, v, cost in pipes:
        graph[u].append((v, cost))
        graph[v].append((u, cost))
    for i, cost in enumerate(wells, 1):
        graph[0].append((i, cost))  # virtual node 0

    visited = set()
    pq = [(0, 0)]  # cost, node
    total = 0

    while pq and len(visited) <= n:
        cost, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        total += cost
        for nei, c in graph[node]:
            if nei not in visited:
                heapq.heappush(pq, (c, nei))
    return total
```

### 84. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree
Given a weighted undirected connected graph with `n` vertices numbered from `0` to `n-1`, and an array `edges`,  
find all the critical and pseudo-critical edges in the minimum spanning tree (MST) of the graph.

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1
        return True

def solution(n, edges):
    edges = sorted([(w, u, v, i) for i, (u, v, w) in enumerate(edges)])
    
    def mst(exclude=-1, force=-1):
        uf = UnionFind(n)
        cost = 0
        count = 0
        if force != -1:
            w, u, v, _ = edges[force]
            if uf.union(u, v):
                cost += w
                count += 1
        for i, (w, u, v, idx) in enumerate(edges):
            if i == exclude or i == force:
                continue
            if uf.union(u, v):
                cost += w
                count += 1
        return cost if count == n - 1 else float('inf')

    base_cost = mst()
    critical = []
    pseudo = []

    for i in range(len(edges)):
        if mst(exclude=i) > base_cost:
            critical.append(edges[i][3])
        elif mst(force=i) == base_cost:
            pseudo.append(edges[i][3])
    return [critical, pseudo]
```

### 85. Redundant Connection II
In this problem, a rooted tree is a directed graph such that there is exactly one node (the root) for which all other nodes are descendants of that node, plus every node has exactly one parent, except the root.  
An edge is redundant if adding it creates a cycle or a node with two parents.  
Return an edge that can be removed so that the resulting graph is a rooted tree of `n` nodes.

```python
def solution(edges):
    n = len(edges)
    parent = list(range(n + 1))
    cand1 = cand2 = None

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    # detect node with two parents
    parents = [0] * (n + 1)
    for u, v in edges:
        if parents[v] == 0:
            parents[v] = u
        else:
            cand1 = [parents[v], v]
            cand2 = [u, v]

    # Union-Find ignoring cand2 if exists
    for u, v in edges:
        if [u, v] == cand2:
            continue
        pu, pv = find(u), find(v)
        if pu == pv:  # cycle
            return cand1 if cand1 else [u, v]
        parent[pv] = pu
    return cand2
```

### 86. Couples Holding Hands
N couples sit in 2N seats arranged in a row and want to hold hands.  
We want to know the minimum number of swaps so that every couple is sitting side by side.  
A swap consists of choosing any two people, then they stand up and switch seats.

```python
def solution(row):
    n = len(row)
    pos = {val: i for i, val in enumerate(row)}
    swaps = 0

    for i in range(0, n, 2):
        partner = row[i] ^ 1
        if row[i+1] != partner:
            j = pos[partner]
            # swap
            row[i+1], row[j] = row[j], row[i+1]
            pos[row[j]] = j
            pos[partner] = i + 1
            swaps += 1
    return swaps
```

### 87. Sum of Distances in Tree
There is an undirected connected tree with `n` nodes labeled from `0` to `n-1` and `n-1` edges.  
Return an array `ans` of length `n` where `ans[i]` is the sum of the distances between the `i`-th node and all other nodes.

```python
from collections import defaultdict

def solution(n, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    count = [1] * n
    res = [0] * n

    def dfs1(node, parent):
        for child in graph[node]:
            if child != parent:
                dfs1(child, node)
                count[node] += count[child]
                res[node] += res[child] + count[child]

    def dfs2(node, parent):
        for child in graph[node]:
            if child != parent:
                res[child] = res[node] - count[child] + (n - count[child])
                dfs2(child, node)

    dfs1(0, -1)
    dfs2(0, -1)
    return res
```

### 88. Cat and Mouse
A game is played by a cat and a mouse on a graph.  
The mouse starts at node 1 and the cat starts at node 2. The mouse wants to reach node 0 (the hole).  
Return 1 if the mouse wins, 2 if the cat wins, or 0 if it is a draw (assuming both play optimally).

```python
from functools import cache

def solution(graph):
    n = len(graph)

    @cache
    def dp(mouse, cat, turn):
        if turn == 2 * n:
            return 0  # draw
        if mouse == 0:
            return 1  # mouse wins
        if mouse == cat:
            return 2  # cat wins

        if turn % 2 == 0:  # mouse move
            best = 2
            for nei in graph[mouse]:
                result = dp(nei, cat, turn + 1)
                if result == 1:
                    return 1
                if result == 0:
                    best = 0
            return best
        else:  # cat move
            best = 1
            for nei in graph[cat]:
                if nei == 0:
                    continue
                result = dp(mouse, nei, turn + 1)
                if result == 2:
                    return 2
                if result == 0:
                    best = 0
            return best

    return dp(1, 2, 0)
```

### 89. Minimize Malware Spread
You are given a network of `n` nodes represented as an `n x n` adjacency matrix `graph`.  
Some nodes initially have malware. A virus spreads to all nodes in the same connected component.  
You can remove one node from the initial list. Return the node that, if removed, minimizes the number of nodes infected.  
If multiple answers exist, return the node with the smallest index.

```python
from collections import defaultdict

def solution(graph, initial):
    n = len(graph)
    parent = list(range(n))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    for i in range(n):
        for j in range(i):
            if graph[i][j]:
                parent[find(i)] = find(j)

    size = defaultdict(int)
    malware_count = defaultdict(int)
    for i in range(n):
        size[find(i)] += 1
    for i in initial:
        malware_count[find(i)] += 1

    initial.sort()
    max_saved = -1
    result = initial[0]

    for node in initial:
        root = find(node)
        if malware_count[root] == 1:
            if size[root] > max_saved:
                max_saved = size[root]
                result = node
    return result
```

### 90. String Transforms Into Another String
Given two strings `str1` and `str2` of the same length, determine whether you can transform `str1` into `str2` by doing zero or more conversions.  
In one conversion you can convert all occurrences of one character in `str1` to any other lowercase English character.

```python
def solution(str1, str2):
    if str1 == str2:
        return True
    mapping = {}
    for a, b in zip(str1, str2):
        if a in mapping and mapping[a] != b:
            return False
        mapping[a] = b
    # need a free character to break cycles if not all 26 letters are used in str2
    return len(set(str2)) < 26
```

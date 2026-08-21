### Batch 1 (1–15) – Hard Problems

### 1. Longest Increasing Subsequence (O(n log n))  
Given an integer array, return the length of the longest strictly increasing subsequence.

```python
import bisect

def solution(nums):
    tails = []
    for num in nums:
        idx = bisect.bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num
    return len(tails)
```

### 2. Edit Distance  
Given two strings `word1` and `word2`, return the minimum number of operations (insert, delete, replace) required to convert `word1` into `word2`.

```python
def solution(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
        
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

### 3. Coin Change (Minimum Coins)  
Given coins of different denominations and a total amount, return the fewest number of coins needed to make up that amount. Return `-1` if it is impossible.

```python
def solution(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```

### 4. Maximum Subarray Sum (Kadane + Index tracking)  
Find the contiguous subarray with the largest sum and return that sum.

```python
def solution(nums):
    max_current = max_global = nums[0]
    for num in nums[1:]:
        max_current = max(num, max_current + num)
        max_global = max(max_global, max_current)
    return max_global
```

### 5. House Robber II (Circular)  
Houses are arranged in a circle. You cannot rob two adjacent houses. Return the maximum amount you can rob.

```python
def solution(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    def rob_linear(arr):
        prev2 = prev1 = 0
        for num in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + num)
        return prev1
    
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
```

### 6. Longest Common Subsequence  
Given two strings, return the length of their longest common subsequence.

```python
def solution(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

### 7. Word Break  
Given a string `s` and a dictionary of words, determine if `s` can be segmented into a space-separated sequence of one or more dictionary words.

```python
def solution(s, wordDict):
    word_set = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[n]
```

### 8. Combination Sum  
Given distinct integers `candidates` and a target, return all unique combinations where the chosen numbers sum to target. You may use each number unlimited times.

```python
def solution(candidates, target):
    result = []
    def backtrack(start, remaining, path):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i, remaining - candidates[i], path)
            path.pop()
    candidates.sort()
    backtrack(0, target, [])
    return result
```

### 9. Permutations  
Given a list of distinct integers, return all possible permutations.

```python
def solution(nums):
    result = []
    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            path.append(remaining[i])
            backtrack(path, remaining[:i] + remaining[i+1:])
            path.pop()
    backtrack([], nums)
    return result
```

### 10. N-Queens  
Place `n` queens on an `n × n` chessboard so that no two queens attack each other. Return all distinct solutions (board configurations).

```python
def solution(n):
    result = []
    def is_safe(board, row, col):
        for i in range(row):
            if board[i] == col or board[i] - i == col - row or board[i] + i == col + row:
                return False
        return True
    
    def backtrack(row, board):
        if row == n:
            result.append(['.' * c + 'Q' + '.' * (n - c - 1) for c in board])
            return
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1, board)
                board[row] = -1
    
    backtrack(0, [-1] * n)
    return result
```

### 11. Trapping Rain Water  
Given `n` non-negative integers representing an elevation map, compute how much water it can trap after raining.

```python
def solution(height):
    if not height:
        return 0
    n = len(height)
    left_max = [0] * n
    right_max = [0] * n
    
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i-1], height[i])
    
    right_max[-1] = height[-1]
    for i in range(n-2, -1, -1):
        right_max[i] = max(right_max[i+1], height[i])
    
    water = 0
    for i in range(n):
        water += min(left_max[i], right_max[i]) - height[i]
    return water
```

### 12. Largest Rectangle in Histogram  
Given an array of integers representing bar heights, return the area of the largest rectangle that can be formed.

```python
def solution(heights):
    stack = [-1]
    max_area = 0
    heights.append(0)
    
    for i, h in enumerate(heights):
        while stack[-1] != -1 and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    
    heights.pop()
    return max_area
```

### 13. Maximal Rectangle  
Given a binary matrix filled with `'0'` and `'1'`, find the largest rectangle containing only `'1'`s and return its area.

```python
def solution(matrix):
    if not matrix or not matrix[0]:
        return 0
    cols = len(matrix[0])
    heights = [0] * cols
    max_area = 0
    
    for row in matrix:
        for j in range(cols):
            heights[j] = heights[j] + 1 if row[j] == '1' else 0
        max_area = max(max_area, largestRectangleArea(heights))
    return max_area

def largestRectangleArea(heights):
    stack = [-1]
    max_area = 0
    heights.append(0)
    for i, h in enumerate(heights):
        while stack[-1] != -1 and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            width = i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    heights.pop()
    return max_area
```

### 14. Sliding Window Maximum  
Given an array and a sliding window of size `k`, return an array of the maximum values in every window.

```python
from collections import deque

def solution(nums, k):
    q = deque()  # stores indices
    result = []
    
    for i, num in enumerate(nums):
        while q and q[0] <= i - k:
            q.popleft()
        while q and nums[q[-1]] < num:
            q.pop()
        q.append(i)
        if i >= k - 1:
            result.append(nums[q[0]])
    return result
```

### 15. Minimum Window Substring
Given two strings `s` and `t`, return the smallest window in `s` that contains all characters of `t`.  
If no such window exists, return an empty string.

```python
from collections import Counter

def solution(s, t):
    if not t or not s:
        return ""
    
    need = Counter(t)
    missing = len(t)
    left = start = end = 0
    
    for right, char in enumerate(s, 1):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1
        
        if missing == 0:
            while left < right and need[s[left]] < 0:
                need[s[left]] += 1
                left += 1
            if end == 0 or right - left < end - start:
                start, end = left, right
            need[s[left]] += 1
            missing += 1
            left += 1
            
    return s[start:end]
```

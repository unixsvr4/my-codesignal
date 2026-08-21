**Got it.** Here’s **Batch 1 (1–15)** of medium-level CodeSignal-style problems, now with a clear problem description first, followed by a clean Python 3 solution.

---

### 1. Reverse Parentheses
Given a string `s` that consists of lowercase English letters and the characters `(` and `)`, reverse the substrings inside every pair of matching parentheses (including nested ones), then remove all parentheses.  
Return the resulting string.

```python
def solution(s):
    stack = []
    for c in s:
        if c == ')':
            reversed_part = []
            while stack and stack[-1] != '(':
                reversed_part.append(stack.pop())
            if stack:
                stack.pop()  # remove the '('
            stack.extend(reversed_part)
        else:
            stack.append(c)
    return ''.join(stack)
```

### 2. Are Similar
Two arrays are called similar if one can be obtained from the other by swapping at most one pair of elements in one of the arrays.  
Given two arrays `a` and `b`, check whether they are similar.

```python
def solution(a, b):
    if a == b:
        return True
    differences = [i for i in range(len(a)) if a[i] != b[i]]
    if len(differences) != 2:
        return False
    i, j = differences
    return a[i] == b[j] and a[j] == b[i]
```

### 3. Array Change
You are given an array of integers. In one move you can increase any element by 1.  
Find the minimum number of moves required to make the array strictly increasing.

```python
def solution(inputArray):
    moves = 0
    for i in range(1, len(inputArray)):
        if inputArray[i] <= inputArray[i - 1]:
            needed = inputArray[i - 1] - inputArray[i] + 1
            inputArray[i] += needed
            moves += needed
    return moves
```

### 4. Palindrome Rearranging
Given a string, check whether its characters can be rearranged to form a palindrome.

```python
from collections import Counter

def solution(inputString):
    return sum(count % 2 for count in Counter(inputString).values()) <= 1
```

### 5. Is IPv4 Address
An IPv4 address is a string of the form `"A.B.C.D"` where A, B, C, D are integers in the range [0, 255] with no leading zeros.  
Check whether the given string is a valid IPv4 address.

```python
def solution(inputString):
    parts = inputString.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255 or (part[0] == '0' and len(part) > 1):
            return False
    return True
```

### 6. Avoid Obstacles
You are given an array of integers representing obstacle positions on a straight line.  
Find the minimal jump length such that you can jump from position 0 and avoid landing on any obstacle.

```python
def solution(inputArray):
    obstacles = set(inputArray)
    jump = 1
    while True:
        if all(pos % jump != 0 for pos in obstacles):
            return jump
        jump += 1
```

### 7. Box Blur
The box blur algorithm replaces each pixel with the average of itself and its 8 neighbors.  
Given an image (matrix of integers), return the blurred image (the result is smaller by 1 pixel on each side).

```python
def solution(image):
    result = []
    for i in range(1, len(image) - 1):
        row = []
        for j in range(1, len(image[0]) - 1):
            total = sum(
                image[x][y]
                for x in (i - 1, i, i + 1)
                for y in (j - 1, j, j + 1)
            )
            row.append(total // 9)
        result.append(row)
    return result
```

### 8. Minesweeper
Given a boolean matrix where `True` means a mine, return a matrix of the same size where each cell contains the number of adjacent mines (including diagonals). Cells with mines themselves can contain any value.

```python
def solution(matrix):
    rows, cols = len(matrix), len(matrix[0])
    result = [[0] * cols for _ in range(rows)]
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    for i in range(rows):
        for j in range(cols):
            if matrix[i][j]:
                continue
            count = 0
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < rows and 0 <= nj < cols and matrix[ni][nj]:
                    count += 1
            result[i][j] = count
    return result
```

### 9. Deposit Profit
You deposit money with a yearly interest rate.  
How many years will it take for the deposit to reach or exceed a given threshold?

```python
def solution(deposit, rate, threshold):
    years = 0
    while deposit < threshold:
        deposit *= (1 + rate / 100)
        years += 1
    return years
```

### 10. Absolute Values Sum Minimization
Given a sorted array of integers, find the element `x` that minimizes the sum of absolute differences `|a[i] - x|` for all elements.  
If there are multiple answers, return the smallest one.

```python
def solution(a):
    return a[(len(a) - 1) // 2]
```

### 11. Extract Each K-th
Given an array and an integer `k`, remove every `k`-th element (1-based indexing) and return the resulting array.

```python
def solution(inputArray, k):
    return [x for i, x in enumerate(inputArray, 1) if i % k != 0]
```

### 12. First Digit
Find the leftmost digit that appears in the given string.

```python
def solution(inputString):
    for char in inputString:
        if char.isdigit():
            return char
```

### 13. Different Symbols Naive
Given a string, return the number of different characters in it.

```python
def solution(s):
    return len(set(s))
```

### 14. Array Max Consecutive Sum
Given an array of integers and an integer `k`, find the maximum sum of any `k` consecutive elements.

```python
def solution(inputArray, k):
    current_sum = best = sum(inputArray[:k])
    for i in range(k, len(inputArray)):
        current_sum += inputArray[i] - inputArray[i - k]
        best = max(best, current_sum)
    return best
```

### 15. Growing Plant
A plant grows `upSpeed` meters during the day and shrinks `downSpeed` meters at night.  
How many days will it take to reach at least `desiredHeight`?

```python
def solution(upSpeed, downSpeed, desiredHeight):
    if upSpeed >= desiredHeight:
        return 1
    height = 0
    days = 0
    while True:
        days += 1
        height += upSpeed
        if height >= desiredHeight:
            return days
        height -= downSpeed
```

### 13. reverseInParentheses
**Task:** Reverse the strings inside every pair of parentheses (nested ones too), then remove the parentheses.  
```python
def solution(s):
    stack = []
    for char in s:
        if char == ')':
            rev = []
            while stack and stack[-1] != '(':
                rev.append(stack.pop())
            if stack:
                stack.pop()  # remove '('
            stack.extend(rev)
        else:
            stack.append(char)
    return ''.join(stack)
```

### 14. alternatingSums
**Task:** Split people into two teams alternatingly and return the total weights of both teams.  
```python
def solution(a):
    return [sum(a[::2]), sum(a[1::2])]
```

### 15. addBorder
**Task:** Add a border of `*` around a list of strings.  
```python
def solution(picture):
    width = len(picture[0]) + 2
    border = ['*' * width]
    return border + ['*' + row + '*' for row in picture] + border
```

### 16. areSimilar
**Task:** Check if two arrays can become equal by swapping at most one pair of elements.  
```python
def solution(a, b):
    if a == b:
        return True
    diff = [i for i in range(len(a)) if a[i] != b[i]]
    if len(diff) != 2:
        return False
    i, j = diff
    return a[i] == b[j] and a[j] == b[i]
```

### 17. arrayChange
**Task:** Return the minimum number of increments needed so that the array becomes strictly increasing.  
```python
def solution(inputArray):
    moves = 0
    for i in range(1, len(inputArray)):
        if inputArray[i] <= inputArray[i-1]:
            diff = inputArray[i-1] - inputArray[i] + 1
            inputArray[i] += diff
            moves += diff
    return moves
```

### 18. palindromeRearranging
**Task:** Check whether the characters of a string can be rearranged to form a palindrome.  
```python
from collections import Counter

def solution(inputString):
    return sum(v % 2 for v in Counter(inputString).values()) <= 1
```

### 19. areEquallyStrong
**Task:** Two people are equally strong if their strongest arms are equal **and** their weakest arms are equal.  
```python
def solution(yourLeft, yourRight, friendsLeft, friendsRight):
    return ({yourLeft, yourRight} == {friendsLeft, friendsRight})
```

### 20. arrayMaximalAdjacentDifference
**Task:** Find the maximal absolute difference between adjacent elements.  
```python
def solution(inputArray):
    return max(abs(inputArray[i] - inputArray[i+1]) for i in range(len(inputArray)-1))
```

### 21. isIPv4Address
**Task:** Check if the given string is a valid IPv4 address.  
```python
def solution(inputString):
    parts = inputString.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit() or not 0 <= int(part) <= 255 or (part[0] == '0' and len(part) > 1):
            return False
    return True
```

### 22. avoidObstacles
**Task:** Find the minimal jump length that allows you to avoid all obstacles.  
```python
def solution(inputArray):
    obstacles = set(inputArray)
    jump = 1
    while True:
        if all(x % jump != 0 for x in obstacles):
            return jump
        jump += 1
```

### 23. boxBlur
**Task:** Apply a 3×3 box blur to an image (return the averaged center pixels).  
```python
def solution(image):
    rows, cols = len(image), len(image[0])
    result = []
    for i in range(1, rows-1):
        row = []
        for j in range(1, cols-1):
            total = sum(image[x][y] for x in range(i-1, i+2) for y in range(j-1, j+2))
            row.append(total // 9)
        result.append(row)
    return result
```

### 24. minesweeper
**Task:** Given a boolean matrix of mines, return the classic Minesweeper numbers matrix.  
```python
def solution(matrix):
    rows, cols = len(matrix), len(matrix[0])
    result = [[0]*cols for _ in range(rows)]
    directions = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j]:
                continue
            count = 0
            for di, dj in directions:
                ni, nj = i+di, j+dj
                if 0 <= ni < rows and 0 <= nj < cols and matrix[ni][nj]:
                    count += 1
            result[i][j] = count
    return result
```

### 25. arrayReplace
**Task:** Replace all occurrences of `elemToReplace` with `substitutionElem`.  
```python
def solution(inputArray, elemToReplace, substitutionElem):
    return [substitutionElem if x == elemToReplace else x for x in inputArray]
```

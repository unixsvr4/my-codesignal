### 86. knapsackLight (reminder – already covered)
```python
def solution(value1, weight1, value2, weight2, maxW):
    can1 = weight1 <= maxW
    can2 = weight2 <= maxW
    if can1 and can2:
        if weight1 + weight2 <= maxW:
            return value1 + value2
        return max(value1, value2)
    if can1:
        return value1
    if can2:
        return value2
    return 0
```

### 87. longestDigitsPrefix
**Task:** Return the longest prefix of the string that consists only of digits.  
```python
def solution(inputString):
    result = []
    for c in inputString:
        if c.isdigit():
            result.append(c)
        else:
            break
    return ''.join(result)
```

### 88. digitDegree
**Task:** How many times do you need to replace a number with the sum of its digits until you get a single digit?  
```python
def solution(n):
    degree = 0
    while n >= 10:
        n = sum(int(d) for d in str(n))
        degree += 1
    return degree
```

### 89. bishopAndPawn
**Task:** Check whether a bishop can capture a pawn in one move on an empty chessboard.  
```python
def solution(bishop, pawn):
    return abs(ord(bishop[0]) - ord(pawn[0])) == abs(int(bishop[1]) - int(pawn[1]))
```

### 90. isBeautifulString
**Task:** A string is beautiful if each letter appears no more times than the previous letter in the alphabet.  
```python
from collections import Counter

def solution(inputString):
    cnt = Counter(inputString)
    for c in range(ord('b'), ord('z') + 1):
        if cnt[chr(c)] > cnt[chr(c - 1)]:
            return False
    return True
```

### 91. findEmailDomain
**Task:** Return the domain part of an email address (everything after the last `@`).  
```python
def solution(address):
    return address.split('@')[-1]
```

### 92. electionsWinners
**Task:** Given current votes and remaining votes `k`, how many candidates can still become the unique winner?  
```python
def solution(votes, k):
    max_votes = max(votes)
    if k == 0:
        return 1 if votes.count(max_votes) == 1 else 0
    return sum(1 for v in votes if v + k > max_votes)
```

### 93. isMAC48Address
**Task:** Check whether the given string is a valid MAC-48 address.  
```python
def solution(inputString):
    parts = inputString.split('-')
    if len(parts) != 6:
        return False
    for part in parts:
        if len(part) != 2 or not all(c in '0123456789ABCDEFabcdef' for c in part):
            return False
    return True
```

### 94. buildPalindrome
**Task:** Find the shortest palindrome that can be obtained by adding characters in front of the given string.  
```python
def solution(st):
    for i in range(len(st)):
        candidate = st + st[:i][::-1]
        if candidate == candidate[::-1]:
            return candidate
    return st + st[::-1]
```

### 95. electionsWinners (already shown above)

### 96. deleteDigit
**Task:** Delete one digit from the number to form the largest possible number.  
```python
def solution(n):
    s = str(n)
    return max(int(s[:i] + s[i+1:]) for i in range(len(s)))
```

### 97. longestWord
**Task:** Return the longest word (sequence of English letters) in the given text.  
```python
import re

def solution(text):
    words = re.findall(r'[A-Za-z]+', text)
    return max(words, key=len)
```

### 98. validTime
**Task:** Check whether the given string represents a valid 24-hour time (`HH:MM`).  
```python
def solution(time):
    h, m = map(int, time.split(':'))
    return 0 <= h <= 23 and 0 <= m <= 59
```

### 99. sumUpNumbers
**Task:** Sum all numbers that appear in the given string.  
```python
import re

def solution(inputString):
    numbers = re.findall(r'\d+', inputString)
    return sum(int(num) for num in numbers)
```

### 100. differentSquares
**Task:** Count how many different 2×2 squares appear in the given matrix.  
```python
def solution(matrix):
    squares = set()
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1):
            square = (matrix[i][j], matrix[i][j+1],
                      matrix[i+1][j], matrix[i+1][j+1])
            squares.add(square)
    return len(squares)
```

### 16. Knapsack Light
You have two items with given values and weights, and a maximum weight you can carry.  
You may take at most one of each item. Return the maximum total value you can obtain without exceeding the weight limit.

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

### 17. Longest Digits Prefix
Given a string, return the longest prefix that consists only of digits.  
If the string does not start with a digit, return an empty string.

```python
def solution(inputString):
    result = []
    for char in inputString:
        if char.isdigit():
            result.append(char)
        else:
            break
    return ''.join(result)
```

### 18. Digit Degree
Define the digit degree of a positive integer as the number of times you must replace the number by the sum of its digits until you get a single-digit number.  
Given an integer, return its digit degree.

```python
def solution(n):
    degree = 0
    while n >= 10:
        n = sum(int(d) for d in str(n))
        degree += 1
    return degree
```

### 19. Bishop and Pawn
Given the positions of a bishop and a pawn on a chessboard (in algebraic notation, e.g. `"a1"`, `"c3"`),  
check whether the bishop can capture the pawn in one move (the board is otherwise empty).

```python
def solution(bishop, pawn):
    return abs(ord(bishop[0]) - ord(pawn[0])) == abs(int(bishop[1]) - int(pawn[1]))
```

### 20. Is Beautiful String
A string is called beautiful if each letter of the alphabet appears in it no more times than the previous letter  
(i.e. the counts are non-increasing from `'a'` to `'z'`).  
Check whether the given string is beautiful.

```python
from collections import Counter

def solution(inputString):
    counts = Counter(inputString)
    for c in range(ord('b'), ord('z') + 1):
        if counts[chr(c)] > counts[chr(c - 1)]:
            return False
    return True
```

### 21. Find Email Domain
Given an email address as a string, return its domain part (everything after the last `@` symbol).

```python
def solution(address):
    return address.split('@')[-1]
```

### 22. Elections Winners
Given an array of current vote counts for candidates and an integer `k` (the number of remaining votes),  
return how many candidates still have a chance to become the unique winner if they receive some of the remaining votes.

```python
def solution(votes, k):
    max_votes = max(votes)
    if k == 0:
        return 1 if votes.count(max_votes) == 1 else 0
    return sum(1 for v in votes if v + k > max_votes)
```

### 23. Is MAC48 Address
A media access control address (MAC-48) is a string of the form `"XX-XX-XX-XX-XX-XX"`  
where each `X` is a hexadecimal digit (0-9 or A-F).  
Check whether the given string is a valid MAC-48 address.

```python
def solution(inputString):
    parts = inputString.split('-')
    if len(parts) != 6:
        return False
    hex_digits = set('0123456789ABCDEFabcdef')
    for part in parts:
        if len(part) != 2 or not all(c in hex_digits for c in part):
            return False
    return True
```

### 24. Build Palindrome
Given a string, find the shortest palindrome that can be obtained by adding some characters in front of it.

```python
def solution(st):
    for i in range(len(st)):
        candidate = st + st[:i][::-1]
        if candidate == candidate[::-1]:
            return candidate
    return st + st[::-1]
```

### 25. Delete Digit
Given an integer, delete exactly one digit from it so that the resulting number is as large as possible.  
Return that largest number.

```python
def solution(n):
    s = str(n)
    return max(int(s[:i] + s[i+1:]) for i in range(len(s)))
```

### 26. Longest Word
Given a string consisting of English letters, digits, spaces and punctuation,  
return the longest word (a maximal consecutive sequence of English letters).  
If there are multiple answers, return the first one that appears.

```python
import re

def solution(text):
    words = re.findall(r'[A-Za-z]+', text)
    return max(words, key=len) if words else ''
```

### 27. Valid Time
Check whether the given string represents a correct time in 24-hour format (`"HH:MM"`).

```python
def solution(time):
    try:
        hours, minutes = map(int, time.split(':'))
        return 0 <= hours <= 23 and 0 <= minutes <= 59
    except:
        return False
```

### 28. Sum Up Numbers
Given a string, find the sum of all numbers that appear in it  
(numbers are maximal consecutive sequences of digits).

```python
import re

def solution(inputString):
    numbers = re.findall(r'\d+', inputString)
    return sum(int(num) for num in numbers)
```

### 29. Different Squares
Given a rectangular matrix of integers, count how many different 2×2 squares it contains.

```python
def solution(matrix):
    squares = set()
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1):
            square = (
                matrix[i][j], matrix[i][j+1],
                matrix[i+1][j], matrix[i+1][j+1]
            )
            squares.add(square)
    return len(squares)
```

### 30. Most Frequent Digit Sum
Given a positive integer `n`, compute the digit sum repeatedly until you get a single digit,  
and return how many times each possible digit sum appears during the process (the most frequent one).  
(Classic “digit degree” related counting variant.)

```python
from collections import Counter

def solution(n):
    counts = Counter()
    while n > 0:
        s = sum(int(d) for d in str(n))
        counts[s] += 1
        if s < 10:
            break
        n = s
    return counts.most_common(1)[0][0]
```

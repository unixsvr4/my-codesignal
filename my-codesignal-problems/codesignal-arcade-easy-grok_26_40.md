### 26. evenDigitsOnly
**Task:** Check whether all digits in the given number are even.  
```python
def solution(n):
    return all(int(d) % 2 == 0 for d in str(n))
```

### 27. variableName
**Task:** Check if the given string is a valid variable name (starts with letter/underscore, contains only letters, digits, underscores).  
```python
def solution(name):
    if not name or name[0].isdigit():
        return False
    return all(c.isalnum() or c == '_' for c in name)
```

### 28. alphabeticShift
**Task:** Shift every letter in the string one position forward in the alphabet (`z` → `a`).  
```python
def solution(inputString):
    return ''.join(chr((ord(c) - ord('a') + 1) % 26 + ord('a')) for c in inputString)
```

### 29. chessBoardCellColor
**Task:** Check whether two chessboard cells have the same color.  
```python
def solution(cell1, cell2):
    def color(cell):
        return (ord(cell[0]) + int(cell[1])) % 2
    return color(cell1) == color(cell2)
```

### 30. circleOfNumbers
**Task:** Given `n` numbers on a circle and a starting number `firstNumber`, return the number that is opposite to it.  
```python
def solution(n, firstNumber):
    return (firstNumber + n // 2) % n
```

### 31. depositProfit
**Task:** How many years are needed for a deposit to reach or exceed the desired threshold with yearly interest.  
```python
def solution(deposit, rate, threshold):
    years = 0
    while deposit < threshold:
        deposit *= (1 + rate / 100)
        years += 1
    return years
```

### 32. absoluteValuesSumMinimization
**Task:** Find the element in a sorted array that minimizes the sum of absolute differences with all other elements (the median).  
```python
def solution(a):
    return a[(len(a) - 1) // 2]
```

### 33. addTwoDigits (The Core)
**Task:** Return the sum of the two digits of a two-digit number.  
```python
def solution(n):
    return n // 10 + n % 10
```

### 34. largestNumber (The Core)
**Task:** Return the largest number consisting of `n` digits (all 9s).  
```python
def solution(n):
    return 10**n - 1
```

### 35. candies (The Core)
**Task:** How many candies will each child get if you distribute as many as possible equally among `n` children.  
```python
def solution(n, m):
    return (m // n) * n
```

### 36. seatsInTheater (The Core)
**Task:** Calculate how many people are sitting behind you and to your left (including your column).  
```python
def solution(nCols, nRows, col, row):
    return (nCols - col + 1) * (nRows - row)
```

### 37. maxMultiple (The Core)
**Task:** Find the largest multiple of `divisor` that is ≤ `bound`.  
```python
def solution(divisor, bound):
    return bound - (bound % divisor)
```

### 38. lateRide (The Core)
**Task:** Given minutes past midnight, return the sum of the digits of the digital clock time (hhmm).  
```python
def solution(n):
    hours = n // 60
    minutes = n % 60
    return hours // 10 + hours % 10 + minutes // 10 + minutes % 10
```

### 39. phoneCall (The Core)
**Task:** How many minutes can you talk with a given budget under a three-tier pricing scheme.  
```python
def solution(min1, min2_10, min11, s):
    if s < min1:
        return 0
    s -= min1
    if s < 9 * min2_10:
        return 1 + s // min2_10
    s -= 9 * min2_10
    return 10 + s // min11
```

### 40. reachNextLevel (The Core)
**Task:** Check whether you can reach the next level with the current experience, threshold, and reward.  
```python
def solution(experience, threshold, reward):
    return experience + reward >= threshold
```

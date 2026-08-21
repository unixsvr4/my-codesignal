### 1. add
**Task:** Return the sum of two numbers.  
```python
def solution(param1, param2):
    return param1 + param2
```

### 2. centuryFromYear
**Task:** Given a year, return the century it belongs to.  
```python
def solution(year):
    return (year + 99) // 100
```

### 3. checkPalindrome
**Task:** Check whether the given string is a palindrome.  
```python
def solution(inputString):
    return inputString == inputString[::-1]
```

### 4. adjacentElementsProduct
**Task:** Find the maximal product of adjacent elements in an array.  
```python
def solution(inputArray):
    return max(inputArray[i] * inputArray[i+1] for i in range(len(inputArray)-1))
```

### 5. shapeArea
**Task:** Find the area of an n-interesting polygon.  
```python
def solution(n):
    return n**2 + (n-1)**2
```

### 6. makeArrayConsecutive2
**Task:** How many numbers are missing to make the array consecutive?  
```python
def solution(statues):
    return max(statues) - min(statues) - len(statues) + 1
```

### 7. almostIncreasingSequence
**Task:** Check if you can make the sequence strictly increasing by removing at most one element.  
```python
def solution(sequence):
    def is_increasing(arr):
        return all(arr[i] < arr[i+1] for i in range(len(arr)-1))
    
    for i in range(len(sequence)):
        if is_increasing(sequence[:i] + sequence[i+1:]):
            return True
    return False
```

### 8. matrixElementsSum
**Task:** Sum all elements that are not below a 0 in the matrix.  
```python
def solution(matrix):
    total = 0
    banned = set()
    for col in range(len(matrix[0])):
        for row in range(len(matrix)):
            if col in banned:
                break
            if matrix[row][col] == 0:
                banned.add(col)
            else:
                total += matrix[row][col]
    return total
```

### 9. allLongestStrings
**Task:** Return all longest strings from the array.  
```python
def solution(inputArray):
    max_len = max(len(s) for s in inputArray)
    return [s for s in inputArray if len(s) == max_len]
```

### 10. commonCharacterCount
**Task:** Count common characters between two strings (with multiplicity).  
```python
from collections import Counter

def solution(s1, s2):
    return sum((Counter(s1) & Counter(s2)).values())
```

### 11. isLucky
**Task:** A ticket is lucky if the sum of the first half of its digits equals the sum of the second half.  
```python
def solution(n):
    s = str(n)
    mid = len(s) // 2
    return sum(map(int, s[:mid])) == sum(map(int, s[mid:]))
```

### 12. sortByHeight
**Task:** Sort the people by height while keeping the trees (-1) in place.  
```python
def solution(a):
    people = sorted([x for x in a if x != -1])
    j = 0
    for i in range(len(a)):
        if a[i] != -1:
            a[i] = people[j]
            j += 1
    return a
```

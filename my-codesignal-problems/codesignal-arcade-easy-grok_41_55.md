### 41. knapsackLight (The Core)
**Task:** You can carry at most one of two items. Return the maximum value you can take without exceeding the weight limit.  
```python
def solution(value1, weight1, value2, weight2, maxW):
    if weight1 + weight2 <= maxW:
        return value1 + value2
    if weight1 <= maxW and weight2 <= maxW:
        return max(value1, value2)
    if weight1 <= maxW:
        return value1
    if weight2 <= maxW:
        return value2
    return 0
```

### 42. extraNumber (The Core)
**Task:** Two of the three numbers are equal. Return the one that is different.  
```python
def solution(a, b, c):
    return a ^ b ^ c
```

### 43. isInfiniteProcess (The Core)
**Task:** You repeatedly increment `a` and decrement `b` while `a < b`. Will this process run forever?  
```python
def solution(a, b):
    return a > b or (b - a) % 2 == 1
```

### 44. arithmeticExpression (The Core)
**Task:** Check whether you can obtain `c` by inserting one of `+`, `-`, `*`, `/` between `a` and `b`.  
```python
def solution(a, b, c):
    return a + b == c or a - b == c or a * b == c or (b != 0 and a / b == c)
```

### 45. tennisSet (The Core)
**Task:** Determine if the given scores form a valid finished tennis set.  
```python
def solution(score1, score2):
    mx, mn = max(score1, score2), min(score1, score2)
    return (mx == 6 and mn < 5) or (mx == 7 and 5 <= mn <= 6)
```

### 46. willYou (The Core)
**Task:** Logical check: return `True` only in the specific combination of young/beautiful/loved conditions.  
```python
def solution(young, beautiful, loved):
    return (young and beautiful) != loved
```

### 47. metroCard (The Core)
**Task:** Given the number of days of the previous metro card, return possible day counts for the next card.  
```python
def solution(lastNumberOfDays):
    if lastNumberOfDays == 28 or lastNumberOfDays == 30:
        return [31]
    return [28, 30, 31]
```

### 48. killKthBit (The Core – Corner of 0s and 1s)
**Task:** Kill (set to 0) the k-th bit of the given number (1-based from the right).  
```python
def solution(n, k):
    return n & ~(1 << (k - 1))
```

### 49. arrayPacking (The Core)
**Task:** Pack an array of up to 4 integers (0–255) into a single 32-bit integer (little-endian).  
```python
def solution(a):
    result = 0
    for i, val in enumerate(a):
        result |= val << (8 * i)
    return result
```

### 50. rangeBitCount (The Core)
**Task:** Count the total number of `1` bits in all numbers from `a` to `b` inclusive.  
```python
def solution(a, b):
    return sum(bin(i).count('1') for i in range(a, b + 1))
```

### 51. mirrorBits (The Core)
**Task:** Reverse the bits of a given 32-bit integer (ignoring leading zeros).  
```python
def solution(a):
    return int(bin(a)[2:][::-1], 2)
```

### 52. secondRightmostZeroBit (The Core)
**Task:** Find the position of the second rightmost zero bit (return `2` raised to that power).  
```python
def solution(n):
    return 2 ** bin(n)[::-1].find('0', bin(n)[::-1].find('0') + 1)
```

### 53. swapAdjacentBits (The Core)
**Task:** Swap every pair of adjacent bits in the binary representation.  
```python
def solution(n):
    return ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)
```

### 54. differentRightmostBit (The Core)
**Task:** Find the rightmost bit where two numbers differ (return `2` raised to that power).  
```python
def solution(n, m):
    return (n ^ m) & -(n ^ m)
```

### 55. equalPairOfBits (The Core)
**Task:** Find the rightmost bit where both numbers have the same value (return `2` raised to that power).  
```python
def solution(n, m):
    return ~(n ^ m) & -~(n ^ m)
```

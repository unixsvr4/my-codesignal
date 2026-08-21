### 71. isSmooth
**Task:** An array is smooth if its first and last elements are equal and equal to the middle element(s).  
```python
def solution(arr):
    n = len(arr)
    if n % 2 == 1:
        mid = arr[n // 2]
    else:
        mid = arr[n // 2 - 1] + arr[n // 2]
    return arr[0] == arr[-1] == mid
```

### 72. replaceMiddle
**Task:** If the array length is odd, replace the middle element with the sum of the two middle elements (effectively removing one).  
```python
def solution(arr):
    n = len(arr)
    if n % 2 == 0:
        mid = n // 2
        return arr[:mid-1] + [arr[mid-1] + arr[mid]] + arr[mid+1:]
    return arr
```

### 73. isPower
**Task:** Check whether the given number is a perfect power (a^b where b > 1).  
```python
def solution(n):
    if n == 1:
        return True
    for b in range(2, int(n**0.5) + 1):
        a = round(n ** (1 / b))
        if a ** b == n:
            return True
    return False
```

### 74. isSumOfConsecutive2
**Task:** Count how many ways the number can be written as a sum of at least two consecutive positive integers.  
```python
def solution(n):
    count = 0
    for length in range(2, n + 1):
        # length * (2*a + length - 1) / 2 == n
        if (2 * n) % length == 0:
            temp = (2 * n) // length - length + 1
            if temp > 0 and temp % 2 == 0:
                count += 1
    return count
```

### 75. squareDigitsSequence
**Task:** Start with `a0`. Each next element is the sum of the squares of digits of the previous. How many elements until a value repeats?  
```python
def solution(a0):
    seen = set()
    current = a0
    while current not in seen:
        seen.add(current)
        current = sum(int(d)**2 for d in str(current))
    return len(seen) + 1
```

### 76. pagesNumberingWithInk
**Task:** How many pages can you number with the given amount of ink (each digit costs 1 unit)?  
```python
def solution(current, numberOfDigits):
    pages = 0
    while numberOfDigits > 0:
        digits_needed = len(str(current))
        if numberOfDigits < digits_needed:
            break
        numberOfDigits -= digits_needed
        current += 1
        pages += 1
    return pages
```

### 77. comfortableNumbers
**Task:** Count pairs `(a, b)` where `l ≤ a < b ≤ r` and each is in the other’s comfortable range (sum of digits).  
```python
def solution(l, r):
    def digit_sum(x):
        return sum(int(d) for d in str(x))
    
    count = 0
    for a in range(l, r + 1):
        s = digit_sum(a)
        for b in range(a + 1, r + 1):
            if abs(a - b) <= s and abs(a - b) <= digit_sum(b):
                count += 1
    return count
```

### 78. weakNumbers
**Task:** Find the weakness of the weakest numbers in the range 1…n and how many such numbers exist.  
```python
def solution(n):
    def divisors(x):
        return sum(1 for i in range(1, x+1) if x % i == 0)
    
    divs = [divisors(i) for i in range(1, n+1)]
    weakness = [sum(1 for j in range(i) if divs[j] > divs[i]) for i in range(n)]
    max_weak = max(weakness)
    return [max_weak, weakness.count(max_weak)]
```

### 79. createArray (already covered earlier – quick reminder)
```python
def solution(size):
    return [1] * size
```

### 80. firstReverseTry (reminder)
```python
def solution(arr):
    if len(arr) > 1:
        arr[0], arr[-1] = arr[-1], arr[0]
    return arr
```

### 81. extractEachKth
**Task:** Remove every k-th element from the array.  
```python
def solution(inputArray, k):
    return [x for i, x in enumerate(inputArray, 1) if i % k != 0]
```

### 82. firstDigit
**Task:** Return the leftmost digit that appears in the string.  
```python
def solution(inputString):
    for c in inputString:
        if c.isdigit():
            return c
```

### 83. differentSymbolsNaive
**Task:** Count the number of different characters in the string.  
```python
def solution(s):
    return len(set(s))
```

### 84. arrayMaxConsecutiveSum
**Task:** Find the maximal sum of any `k` consecutive elements.  
```python
def solution(inputArray, k):
    current = sum(inputArray[:k])
    best = current
    for i in range(k, len(inputArray)):
        current += inputArray[i] - inputArray[i - k]
        best = max(best, current)
    return best
```

### 85. growingPlant
**Task:** A plant grows `upSpeed` during the day and shrinks `downSpeed` at night. How many days to reach `desiredHeight`?  
```python
def solution(upSpeed, downSpeed, desiredHeight):
    if upSpeed >= desiredHeight:
        return 1
    days = 0
    height = 0
    while True:
        days += 1
        height += upSpeed
        if height >= desiredHeight:
            return days
        height -= downSpeed
```

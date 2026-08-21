### 31. Chess Knight
Given the position of a knight on a chessboard (e.g. `"a1"`), return how many different squares it can move to in one move.

```python
def solution(cell):
    x, y = ord(cell[0]) - ord('a'), int(cell[1]) - 1
    moves = [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]
    count = 0
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 8 and 0 <= ny < 8:
            count += 1
    return count
```

### 32. Delete Digit (already shown earlier – improved version kept for reference)
Given an integer, delete exactly one digit so that the resulting number is maximized.

```python
def solution(n):
    s = str(n)
    return max(int(s[:i] + s[i+1:]) for i in range(len(s)))
```

### 33. Longest Word (reminder with cleaner version)
Return the longest sequence of English letters in the text.

```python
import re

def solution(text):
    words = re.findall(r'[A-Za-z]+', text)
    return max(words, key=len) if words else ""
```

### 34. Valid Time
Check if the string is a valid time in `"HH:MM"` 24-hour format.

```python
def solution(time):
    try:
        h, m = map(int, time.split(':'))
        return 0 <= h <= 23 and 0 <= m <= 59
    except ValueError:
        return False
```

### 35. Sum Up Numbers
Sum all numbers that appear inside the given string.

```python
import re

def solution(inputString):
    return sum(int(x) for x in re.findall(r'\d+', inputString))
```

### 36. Different Squares
Count the number of distinct 2×2 submatrices in the given matrix.

```python
def solution(matrix):
    seen = set()
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1):
            square = (matrix[i][j], matrix[i][j+1],
                      matrix[i+1][j], matrix[i+1][j+1])
            seen.add(square)
    return len(seen)
```

### 37. Digits Product
Given an integer `product`, find the smallest positive integer such that the product of its digits equals `product`.  
Return `-1` if no such number exists.

```python
def solution(product):
    if product == 0:
        return 10
    if product < 10:
        return product

    digits = []
    for d in range(9, 1, -1):
        while product % d == 0:
            digits.append(d)
            product //= d

    if product != 1:
        return -1

    return int(''.join(map(str, reversed(digits))))
```

### 38. File Naming
Given a list of file names, return a new list where duplicate names are renamed by appending `(1)`, `(2)`, etc. in the order they appear.

```python
def solution(names):
    seen = {}
    result = []
    for name in names:
        if name not in seen:
            seen[name] = 0
            result.append(name)
        else:
            seen[name] += 1
            new_name = f"{name}({seen[name]})"
            while new_name in seen:
                seen[name] += 1
                new_name = f"{name}({seen[name]})"
            seen[new_name] = 0
            result.append(new_name)
    return result
```

### 39. Message From Binary Code
You are given a binary string representing a message encoded with 8-bit ASCII.  
Decode it back into the original string.

```python
def solution(code):
    return ''.join(chr(int(code[i:i+8], 2)) for i in range(0, len(code), 8))
```

### 40. Spiral Numbers
Generate an `n × n` matrix filled with numbers from 1 to `n²` in spiral order (clockwise starting from top-left).

```python
def solution(n):
    matrix = [[0] * n for _ in range(n)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right, down, left, up
    x = y = d = 0
    for num in range(1, n * n + 1):
        matrix[x][y] = num
        nx, ny = x + directions[d][0], y + directions[d][1]
        if 0 <= nx < n and 0 <= ny < n and matrix[nx][ny] == 0:
            x, y = nx, ny
        else:
            d = (d + 1) % 4
            x += directions[d][0]
            y += directions[d][1]
    return matrix
```

### 41. Sudoku
Check whether a 9×9 Sudoku board is valid (rows, columns and 3×3 boxes contain digits 1-9 with no repeats).  
Empty cells are represented by `0` or `'.'`.

```python
def solution(grid):
    def is_valid_group(group):
        nums = [x for x in group if x != 0 and x != '.']
        return len(nums) == len(set(nums))

    # Check rows
    for row in grid:
        if not is_valid_group(row):
            return False

    # Check columns
    for col in zip(*grid):
        if not is_valid_group(col):
            return False

    # Check 3x3 boxes
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            box = [grid[x][y] for x in range(i, i+3) for y in range(j, j+3)]
            if not is_valid_group(box):
                return False

    return True
```

### 42. Numbers Grouping
Given an array of integers, group them into the smallest number of groups such that the difference between the maximum and minimum in each group is ≤ 1.  
Return the number of groups needed.

```python
def solution(a):
    from collections import Counter
    count = Counter(a)
    groups = 0
    for num in sorted(count):
        while count[num] > 0:
            groups += 1
            count[num] -= 1
            if count[num + 1] > 0:
                count[num + 1] -= 1
    return groups
```

### 43. Digit Sum Max
Find two numbers in the array whose digit sums are equal and that produce the maximum possible sum.  
Return that maximum sum, or `-1` if no such pair exists.

```python
from collections import defaultdict

def solution(a):
    digit_sum = lambda x: sum(int(d) for d in str(x))
    groups = defaultdict(list)

    for num in a:
        groups[digit_sum(num)].append(num)

    max_sum = -1
    for nums in groups.values():
        if len(nums) >= 2:
            nums.sort(reverse=True)
            max_sum = max(max_sum, nums[0] + nums[1])

    return max_sum
```

### 44. Beautiful String (variant)
Count how many characters you need to delete to make the string “beautiful” (no letter appears more times than the previous letter in the alphabet).

```python
from collections import Counter

def solution(s):
    counts = [0] * 26
    for c in s:
        counts[ord(c) - ord('a')] += 1

    deletions = 0
    for i in range(1, 26):
        if counts[i] > counts[i-1]:
            deletions += counts[i] - counts[i-1]
            counts[i] = counts[i-1]
    return deletions
```

### 45. Array Mode
Find the mode (most frequent element) of the array.  
If there are multiple modes, return the smallest one.

```python
from collections import Counter

def solution(a):
    count = Counter(a)
    max_freq = max(count.values())
    modes = [k for k, v in count.items() if v == max_freq]
    return min(modes)
```

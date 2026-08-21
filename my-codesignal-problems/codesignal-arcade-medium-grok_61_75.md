### 61. Array Complex Elements Product
Given an array of complex numbers represented as pairs `[real, imaginary]`,  
return the product of all of them as another pair `[real, imaginary]`.

```python
def solution(real, imag):
    res_real, res_imag = 1, 0
    for r, i in zip(real, imag):
        new_real = res_real * r - res_imag * i
        new_imag = res_real * i + res_imag * r
        res_real, res_imag = new_real, new_imag
    return [res_real, res_imag]
```

### 62. Crossroad
There are `n` cars approaching a crossroad. Each car has a direction (N, S, E, W).  
Cars coming from opposite directions do not collide. Cars coming from perpendicular directions may collide.  
Return the number of pairs of cars that can collide.

```python
from collections import Counter

def solution(directions):
    count = Counter(directions)
    return (count['N'] * count['E'] + count['N'] * count['W'] +
            count['S'] * count['E'] + count['S'] * count['W'])
```

### 63. Adjacent Elements Product (medium variant)
Find the maximal product of adjacent elements **after** you are allowed to rearrange the array in any order.

```python
def solution(inputArray):
    inputArray.sort()
    return max(inputArray[0] * inputArray[1], inputArray[-1] * inputArray[-2])
```

### 64. Beautiful String Count
How many deletions are needed so that no letter appears more times than the previous letter in the alphabet?

```python
from collections import Counter

def solution(s):
    counts = [0] * 26
    for c in s:
        counts[ord(c) - ord('a')] += 1

    deletions = 0
    for i in range(25, 0, -1):
        if counts[i] >= counts[i-1]:
            need = counts[i] - max(0, counts[i-1] - 1)
            deletions += need
            counts[i] -= need
    return deletions
```

### 65. Digit Character Frequency
Given a string consisting of digits and letters, return the character (digit or letter) that appears most frequently.  
If there is a tie, return the one that appears first in the string.

```python
from collections import Counter

def solution(s):
    count = Counter(s)
    max_freq = max(count.values())
    for c in s:
        if count[c] == max_freq:
            return c
```

### 66. Maximum Sum of Two Non-Overlapping Subarrays
Given an array and two lengths `l` and `m`, find the maximum sum of two non-overlapping contiguous subarrays of those lengths.

```python
def solution(nums, l, m):
    def max_sum(arr, k):
        curr = sum(arr[:k])
        best = curr
        for i in range(k, len(arr)):
            curr += arr[i] - arr[i-k]
            best = max(best, curr)
        return best

    n = len(nums)
    best = float('-inf')

    # l then m
    for i in range(n - l - m + 1):
        left = sum(nums[i:i+l])
        right = max_sum(nums[i+l:], m)
        best = max(best, left + right)

    # m then l
    for i in range(n - m - l + 1):
        left = sum(nums[i:i+m])
        right = max_sum(nums[i+m:], l)
        best = max(best, left + right)

    return best
```

### 67. Rotate Image
You are given an `n × n` 2D matrix representing an image.  
Rotate the image by 90 degrees clockwise **in-place**.

```python
def solution(matrix):
    n = len(matrix)
    # Transpose
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    # Reverse each row
    for row in matrix:
        row.reverse()
    return matrix
```

### 68. Sudoku2 (Validation only)
Check whether a partially filled 9×9 Sudoku board is valid (no conflicts in rows, columns or 3×3 boxes).  
Empty cells are marked with `'.'`.

```python
def solution(grid):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for i in range(9):
        for j in range(9):
            val = grid[i][j]
            if val == '.':
                continue
            box_idx = (i // 3) * 3 + j // 3
            if val in rows[i] or val in cols[j] or val in boxes[box_idx]:
                return False
            rows[i].add(val)
            cols[j].add(val)
            boxes[box_idx].add(val)
    return True
```

### 69. First Duplicate
Given an array of integers between 1 and `n` (the size of the array),  
find the first duplicate number for which the second occurrence has the minimal index.  
If there are no such duplicates, return `-1`.

```python
def solution(a):
    seen = set()
    for num in a:
        if num in seen:
            return num
        seen.add(num)
    return -1
```

### 70. First Not Repeating Character
Given a string, find the first character that does not repeat anywhere in the string.  
If all characters repeat, return `'_'`.

```python
from collections import Counter

def solution(s):
    count = Counter(s)
    for c in s:
        if count[c] == 1:
            return c
    return '_'
```

### 71. Rotate Image (already shown above)

### 72. Is Crypt Solution
A cryptarithm is a mathematical equation where each letter represents a different digit.  
Given a cryptarithm as an array of words and a solution mapping, check whether the solution is correct.

```python
def solution(crypt, solution):
    mapping = {k: v for k, v in solution}
    
    def to_number(word):
        if mapping[word[0]] == '0' and len(word) > 1:
            return None  # leading zero
        return int(''.join(mapping[c] for c in word))
    
    nums = [to_number(w) for w in crypt]
    if None in nums:
        return False
    return nums[0] + nums[1] == nums[2]
```

### 73. Grouping Dishes
Given a list of dishes and their ingredients, return a list of ingredients that appear in at least 2 dishes,  
together with the sorted list of dishes that contain them.

```python
from collections import defaultdict

def solution(dishes):
    ingredient_to_dishes = defaultdict(list)
    for dish in dishes:
        name = dish[0]
        for ing in dish[1:]:
            ingredient_to_dishes[ing].append(name)

    result = []
    for ing in sorted(ingredient_to_dishes):
        if len(ingredient_to_dishes[ing]) >= 2:
            result.append([ing] + sorted(ingredient_to_dishes[ing]))
    return result
```

### 74. Are Following Patterns
Given an array of strings `strings` and a pattern array `patterns`,  
check whether `strings` follows the same pattern (same strings map to same pattern values and vice versa).

```python
def solution(strings, patterns):
    if len(strings) != len(patterns):
        return False
    s_to_p = {}
    p_to_s = {}
    for s, p in zip(strings, patterns):
        if s in s_to_p and s_to_p[s] != p:
            return False
        if p in p_to_s and p_to_s[p] != s:
            return False
        s_to_p[s] = p
        p_to_s[p] = s
    return True
```

### 75. Contains Close Numbers
Given an array of integers and an integer `k`,  
check whether there are two distinct indices `i` and `j` such that `a[i] == a[j]` and `|i - j| ≤ k`.

```python
def solution(nums, k):
    last_index = {}
    for i, num in enumerate(nums):
        if num in last_index and i - last_index[num] <= k:
            return True
        last_index[num] = i
    return False
```

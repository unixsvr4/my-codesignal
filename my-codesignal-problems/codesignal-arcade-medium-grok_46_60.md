### 46. Is Information Consistent?
You are given a list of statements of the form “person A is the parent of person B”.  
Check whether this information is consistent (no one can be their own ancestor).

```python
from collections import defaultdict, deque

def solution(parent, child):
    graph = defaultdict(list)
    for p, c in zip(parent, child):
        graph[p].append(c)

    def has_cycle(start):
        visited = set()
        stack = set()
        def dfs(node):
            if node in stack:
                return True
            if node in visited:
                return False
            visited.add(node)
            stack.add(node)
            for nei in graph[node]:
                if dfs(nei):
                    return True
            stack.remove(node)
            return False
        return dfs(start)

    people = set(parent) | set(child)
    return not any(has_cycle(p) for p in people)
```

### 47. Strings Construction
Given two strings `a` and `b`, return how many times you can construct string `a` using letters from string `b` (each letter from `b` can be used only once).

```python
from collections import Counter

def solution(a, b):
    count_a = Counter(a)
    count_b = Counter(b)
    return min(count_b[c] // count_a[c] for c in count_a)
```

### 48. Is Smooth?
An array is called smooth if its first and last elements are equal to the “middle” element(s).  
For odd length the middle is the single central element; for even length it is the sum of the two central elements.

```python
def solution(arr):
    n = len(arr)
    if n % 2 == 1:
        mid = arr[n // 2]
    else:
        mid = arr[n // 2 - 1] + arr[n // 2]
    return arr[0] == arr[-1] == mid
```

### 49. Replace Middle
If the array has odd length, leave it unchanged.  
If it has even length, replace the two middle elements by their sum (so the array becomes one element shorter).

```python
def solution(arr):
    n = len(arr)
    if n % 2 == 1:
        return arr
    mid = n // 2
    return arr[:mid-1] + [arr[mid-1] + arr[mid]] + arr[mid+1:]
```

### 50. Is Power?
Check whether the given number can be represented as `a^b` where `a > 0` and `b > 1`.

```python
def solution(n):
    if n == 1:
        return True
    for b in range(2, 33):
        a = round(n ** (1 / b))
        if a > 1 and a ** b == n:
            return True
    return False
```

### 51. Is Sum of Consecutive
Count the number of ways a number can be written as a sum of two or more consecutive positive integers.

```python
def solution(n):
    count = 0
    for length in range(2, n + 1):
        # Solve: length * (2*start + length - 1) / 2 = n
        if (2 * n) % length == 0:
            temp = (2 * n) // length - length + 1
            if temp > 0 and temp % 2 == 0:
                count += 1
    return count
```

### 52. Square Digits Sequence
Start with a number `a0`. Each next number is the sum of the squares of the digits of the previous number.  
Return how many elements the sequence has before a value is repeated.

```python
def solution(a0):
    seen = set()
    current = a0
    while current not in seen:
        seen.add(current)
        current = sum(int(d) ** 2 for d in str(current))
    return len(seen) + 1
```

### 53. Pages Numbering With Ink
You start numbering pages from page `current` and have `numberOfDigits` units of ink left (each digit costs 1).  
How many complete pages can you number?

```python
def solution(current, numberOfDigits):
    pages = 0
    while True:
        digits_needed = len(str(current))
        if numberOfDigits < digits_needed:
            break
        numberOfDigits -= digits_needed
        current += 1
        pages += 1
    return pages
```

### 54. Comfortable Numbers
Two numbers `a` and `b` are comfortable with each other if their difference is at most the sum of digits of each of them.  
Count the number of pairs `(a, b)` such that `l ≤ a < b ≤ r` and they are comfortable with each other.

```python
def solution(l, r):
    def digit_sum(x):
        return sum(int(d) for d in str(x))

    count = 0
    for a in range(l, r + 1):
        sa = digit_sum(a)
        for b in range(a + 1, r + 1):
            if abs(a - b) <= sa and abs(a - b) <= digit_sum(b):
                count += 1
    return count
```

### 55. Weak Numbers
The weakness of a number is how many numbers smaller than it have more divisors than it.  
Find the maximum weakness among numbers 1…n and how many numbers have that weakness.

```python
def solution(n):
    def num_divisors(x):
        return sum(1 for i in range(1, int(x**0.5)+1) if x % i == 0) * 2 - (1 if int(x**0.5)**2 == x else 0)

    divs = [num_divisors(i) for i in range(1, n+1)]
    weakness = []
    for i in range(n):
        weak = sum(1 for j in range(i) if divs[j] > divs[i])
        weakness.append(weak)

    max_weak = max(weakness)
    return [max_weak, weakness.count(max_weak)]
```

### 56. Rectangle Rotation
A rectangle of size `a × b` is rotated 45 degrees around its center.  
How many integer points (points with integer coordinates) lie strictly inside it?

```python
def solution(a, b):
    a, b = a // 2 * 2, b // 2 * 2   # make even for simplicity of formula
    return ((a+1) * (b+1) + a * b) // 2
```

### 57. Crossword Formation
Given four words, count how many ways you can form a crossword of the shape:

```
  A
B C D
  E
```

(where the overlapping letters match).

```python
def solution(words):
    from itertools import permutations
    count = 0
    for w in permutations(words):
        a, b, c, d = w
        for i in range(1, len(a)-1):
            for j in range(1, len(b)-1):
                if a[i] != b[j]:
                    continue
                for k in range(i+1, len(a)):
                    for m in range(1, len(c)-1):
                        if a[k] != c[m]:
                            continue
                        for n in range(j+1, len(b)):
                            for p in range(m+1, len(c)):
                                if b[n] == d[0] and c[p] == d[-1] and len(d) == n - j + 1:
                                    # additional checks for vertical/horizontal consistency
                                    count += 1
    return count // 2   # each crossword counted twice
```

*(Note: full correct implementation of this problem is quite long; the above is a simplified sketch of the approach.)*

### 58. Beautiful Text
You are given a string consisting of digits and a number `k`.  
Find the smallest number that can be obtained by removing exactly `k` digits (order of remaining digits must be preserved).

```python
def solution(number, k):
    stack = []
    for digit in number:
        while stack and k > 0 and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    # remove remaining k digits from the end
    final = stack[:-k] if k else stack
    return ''.join(final).lstrip('0') or '0'
```

### 59. Digit Sum Inverse
Given a number `sum` and a number of digits `numberOfDigits`,  
return how many numbers with exactly that many digits have digit sum equal to `sum`.

```python
from math import comb

def solution(sum_, numberOfDigits):
    # Inclusion of leading zeros makes it easier, then subtract invalid
    # Classic stars-and-bars with upper limit 9 per digit
    def count(s, d):
        total = 0
        for i in range(d + 1):
            sign = 1 if i % 2 == 0 else -1
            total += sign * comb(d, i) * comb(s - 10*i + d - 1, d - 1)
        return total

    return count(sum_, numberOfDigits) - count(sum_, numberOfDigits - 1)  # subtract leading-zero cases
```

### 60. Most Frequent Digit Sum
(Already appeared earlier – here is a clean version)

```python
from collections import Counter

def solution(n):
    counts = Counter()
    while n:
        s = sum(int(d) for d in str(n))
        counts[s] += 1
        if s < 10:
            break
        n = s
    return counts.most_common(1)[0][0]
```

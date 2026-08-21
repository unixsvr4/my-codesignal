### 46. Count Different Palindromic Subsequences
Given a string `s`, return the number of different non-empty palindromic subsequences in `s`.  
Since the answer may be very large, return it modulo `10^9 + 7`.

```python
def solution(s):
    MOD = 10**9 + 7
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    for i in range(n):
        dp[i][i] = 1
    
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                low, high = i + 1, j - 1
                while low <= high and s[low] != s[i]:
                    low += 1
                while low <= high and s[high] != s[i]:
                    high -= 1
                if low > high:
                    dp[i][j] = dp[i+1][j-1] * 2 + 2
                elif low == high:
                    dp[i][j] = dp[i+1][j-1] * 2 + 1
                else:
                    dp[i][j] = dp[i+1][j-1] * 2 - dp[low+1][high-1]
            else:
                dp[i][j] = dp[i][j-1] + dp[i+1][j] - dp[i+1][j-1]
            dp[i][j] = (dp[i][j] + MOD) % MOD
    return dp[0][n-1]
```

### 47. Maximum Sum of 3 Non-Overlapping Subarrays
Given an integer array `nums` and an integer `k`, find three non-overlapping subarrays of length `k` with maximum sum and return their starting indices.  
If there are multiple answers, return the lexicographically smallest one.

```python
def solution(nums, k):
    n = len(nums)
    sums = [0] * (n - k + 1)
    sums[0] = sum(nums[:k])
    for i in range(1, len(sums)):
        sums[i] = sums[i-1] - nums[i-1] + nums[i+k-1]

    left = [0] * len(sums)
    best = 0
    for i in range(len(sums)):
        if sums[i] > sums[best]:
            best = i
        left[i] = best

    right = [0] * len(sums)
    best = len(sums) - 1
    for i in range(len(sums) - 1, -1, -1):
        if sums[i] >= sums[best]:
            best = i
        right[i] = best

    max_total = 0
    ans = []
    for j in range(k, len(sums) - k):
        i, l = left[j - k], right[j + k]
        total = sums[i] + sums[j] + sums[l]
        if total > max_total:
            max_total = total
            ans = [i, j, l]
    return ans
```

### 48. Student Attendance Record II
An attendance record for a student can be represented as a string containing only the characters `'A'` (absent), `'L'` (late), and `'P'` (present).  
A student is eligible if they have been absent for strictly fewer than 2 days total and have never been late for 3 or more consecutive days.  
Given an integer `n`, return the number of possible attendance records of length `n` that make a student eligible.  
The answer may be large, so return it modulo `10^9 + 7`.

```python
def solution(n):
    MOD = 10**9 + 7
    # dp[i][a][l] = ways for length i, with a absences, ending with l consecutive L
    dp = [[[0] * 3 for _ in range(2)] for _ in range(n + 1)]
    dp[0][0][0] = 1

    for i in range(1, n + 1):
        for a in range(2):
            for l in range(3):
                # add P
                dp[i][a][0] = (dp[i][a][0] + dp[i-1][a][l]) % MOD
                # add A
                if a > 0:
                    dp[i][a][0] = (dp[i][a][0] + dp[i-1][a-1][l]) % MOD
                # add L
                if l > 0:
                    dp[i][a][l] = (dp[i][a][l] + dp[i-1][a][l-1]) % MOD

    total = 0
    for a in range(2):
        for l in range(3):
            total = (total + dp[n][a][l]) % MOD
    return total
```

### 49. Number of Music Playlists
Your music player contains `n` different songs. You want to listen to `goal` songs (not necessarily different) during your trip.  
To avoid boredom, you will create a playlist so that:  
- Every song is played at least once.  
- A song can only be played again only if `k` other songs have been played.  
Return the number of possible playlists. As the answer can be very large, return it modulo `10^9 + 7`.

```python
def solution(n, goal, k):
    MOD = 10**9 + 7
    dp = [[0] * (n + 1) for _ in range(goal + 1)]
    dp[0][0] = 1

    for i in range(1, goal + 1):
        for j in range(1, min(i, n) + 1):
            dp[i][j] = dp[i-1][j-1] * (n - j + 1) % MOD
            if j > k:
                dp[i][j] = (dp[i][j] + dp[i-1][j] * (j - k)) % MOD
    return dp[goal][n]
```

### 50. Minimum Number of Refueling Stops
A car travels from starting position to a destination which is `target` miles east.  
Along the way there are gas stations. Each `station[i] = [positioni, fueli]` indicates that the `i`-th gas station is `positioni` miles east of the starting position and has `fueli` liters of gas.  
The car starts with an infinite tank of gas, but initially has `startFuel` liters.  
What is the least number of refueling stops the car must make in order to reach its destination? If it cannot reach the destination, return `-1`.

```python
import heapq

def solution(target, startFuel, stations):
    pq = []  # max-heap of fuel
    stations.append([target, 0])
    prev_pos = 0
    fuel = startFuel
    stops = 0

    for pos, f in stations:
        dist = pos - prev_pos
        fuel -= dist
        while fuel < 0 and pq:
            fuel += -heapq.heappop(pq)
            stops += 1
        if fuel < 0:
            return -1
        heapq.heappush(pq, -f)
        prev_pos = pos
    return stops
```

### 51. K Inverse Pairs Array
For an integer array `nums`, an inverse pair is a pair of integers `[i, j]` where `0 <= i < j < nums.length` and `nums[i] > nums[j]`.  
Given two integers `n` and `k`, return the number of different arrays consisting of numbers from `1` to `n` such that there are exactly `k` inverse pairs.  
Since the answer can be huge, return it modulo `10^9 + 7`.

```python
def solution(n, k):
    MOD = 10**9 + 7
    dp = [0] * (k + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        new_dp = [0] * (k + 1)
        prefix = 0
        for j in range(k + 1):
            prefix = (prefix + dp[j]) % MOD
            if j >= i:
                prefix = (prefix - dp[j - i] + MOD) % MOD
            new_dp[j] = prefix
        dp = new_dp
    return dp[k]
```

### 52. Super Egg Drop
You are given `k` identical eggs and you have access to a building with `n` floors.  
You know that there exists a floor `f` where `0 <= f <= n` such that any egg dropped at a floor higher than `f` will break, and any egg dropped at or below floor `f` will not break.  
Return the minimum number of moves that you need to determine `f` with certainty.

```python
def solution(k, n):
    # dp[moves][eggs] = max floors we can cover
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    for m in range(1, n + 1):
        for e in range(1, k + 1):
            dp[m][e] = 1 + dp[m-1][e-1] + dp[m-1][e]
            if dp[m][e] >= n:
                return m
    return n
```

### 53. Minimum Difficulty of a Job Schedule
You want to schedule a list of jobs in `d` days. Jobs are dependent (to work on the `i`-th job, you have to finish all the jobs `j` where `0 <= j < i`).  
You have to finish at least one task every day. The difficulty of a job schedule is the sum of difficulties of each day of the `d` days.  
The difficulty of a day is the maximum difficulty of a job done on that day.  
Return the minimum difficulty of a job schedule. If you cannot find a schedule for the jobs, return `-1`.

```python
def solution(jobDifficulty, d):
    n = len(jobDifficulty)
    if n < d:
        return -1

    dp = [[float('inf')] * (d + 1) for _ in range(n + 1)]
    dp[0][0] = 0

    for i in range(1, n + 1):
        for days in range(1, min(i, d) + 1):
            max_diff = 0
            for j in range(i - 1, days - 2, -1):
                max_diff = max(max_diff, jobDifficulty[j])
                dp[i][days] = min(dp[i][days], dp[j][days - 1] + max_diff)
    return dp[n][d] if dp[n][d] != float('inf') else -1
```

### 54. Maximum Profit in Job Scheduling
We have `n` jobs, where every job is scheduled to be done from `startTime[i]` to `endTime[i]`, obtaining a profit of `profit[i]`.  
You're given the `startTime`, `endTime` and `profit` arrays.  
Return the maximum profit you can take such that there are no two jobs in the subset with overlapping time range.

```python
import bisect

def solution(startTime, endTime, profit):
    jobs = sorted(zip(endTime, startTime, profit))
    n = len(jobs)
    dp = [0] * (n + 1)
    ends = [0] + [e for e, _, _ in jobs]

    for i, (e, s, p) in enumerate(jobs, 1):
        # find latest job that ends before s
        j = bisect.bisect_right(ends, s, 0, i) - 1
        dp[i] = max(dp[i-1], dp[j] + p)
    return dp[n]
```

### 55. Count of Range Sum
Given an integer array `nums` and two integers `lower` and `upper`,  
return the number of range sums that lie in `[lower, upper]` inclusive.  
A range sum `S(i, j)` is defined as the sum of the elements in `nums` between indices `i` and `j` inclusive.

```python
from sortedcontainers import SortedList

def solution(nums, lower, upper):
    prefix = 0
    sorted_prefix = SortedList([0])
    count = 0

    for num in nums:
        prefix += num
        # number of previous prefixes p such that lower <= prefix - p <= upper
        # → prefix - upper <= p <= prefix - lower
        left = sorted_prefix.bisect_left(prefix - upper)
        right = sorted_prefix.bisect_right(prefix - lower)
        count += right - left
        sorted_prefix.add(prefix)
    return count
```

### 56. Reverse Pairs
Given an integer array `nums`, return the number of reverse pairs in the array.  
A reverse pair is a pair `(i, j)` where `0 <= i < j < nums.length` and `nums[i] > 2 * nums[j]`.

```python
from sortedcontainers import SortedList

def solution(nums):
    sorted_list = SortedList()
    count = 0
    for num in reversed(nums):
        # how many numbers already in the list are < num / 2
        count += sorted_list.bisect_left(num / 2)
        sorted_list.add(num)
    return count
```

### 57. Count of Smaller Numbers After Self
Given an integer array `nums`, return an integer array `counts` where `counts[i]` is the number of smaller elements to the right of `nums[i]`.

```python
from sortedcontainers import SortedList

def solution(nums):
    sorted_list = SortedList()
    result = []
    for num in reversed(nums):
        idx = sorted_list.bisect_left(num)
        result.append(idx)
        sorted_list.add(num)
    return result[::-1]
```

### 58. Maximum Sum Circular Subarray
Given a circular integer array `nums` of length `n`, return the maximum possible sum of a non-empty subarray of `nums`.

```python
def solution(nums):
    def kadane(arr):
        max_ending = max_so_far = arr[0]
        for x in arr[1:]:
            max_ending = max(x, max_ending + x)
            max_so_far = max(max_so_far, max_ending)
        return max_so_far

    max_normal = kadane(nums)
    total = sum(nums)
    max_wrap = total + kadane([-x for x in nums])  # min subarray inverted
    if max_wrap == 0:  # all negative
        return max_normal
    return max(max_normal, max_wrap)
```

### 59. Parallel Courses III
You are given an integer `n`, which indicates that there are `n` courses labeled from `1` to `n`.  
You are also given an array `relations` where `relations[i] = [prevCoursei, nextCoursei]`, representing a prerequisite relationship.  
Additionally, you are given a 0-indexed integer array `time` where `time[i]` denotes how many months it takes to complete the `(i+1)`-th course.  
Return the minimum number of months needed to complete all the courses.

```python
from collections import defaultdict, deque

def solution(n, relations, time):
    graph = defaultdict(list)
    indegree = [0] * (n + 1)
    for u, v in relations:
        graph[u].append(v)
        indegree[v] += 1

    # earliest start time for each course
    start = [0] * (n + 1)
    queue = deque()
    for i in range(1, n + 1):
        if indegree[i] == 0:
            queue.append(i)

    while queue:
        node = queue.popleft()
        for nei in graph[node]:
            start[nei] = max(start[nei], start[node] + time[node - 1])
            indegree[nei] -= 1
            if indegree[nei] == 0:
                queue.append(nei)

    return max(start[i] + time[i - 1] for i in range(1, n + 1))
```

### 60. Critical Connections (already shown earlier) / Alternative: Strongly Connected Components (Tarjan)

```python
from collections import defaultdict

def solution(n, connections):  # returns SCCs
    graph = defaultdict(list)
    for u, v in connections:
        graph[u].append(v)

    index = 0
    indices = [-1] * n
    lowlink = [0] * n
    on_stack = [False] * n
    stack = []
    sccs = []

    def strongconnect(v):
        nonlocal index
        indices[v] = lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack[v] = True

        for w in graph[v]:
            if indices[w] == -1:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                lowlink[v] = min(lowlink[v], indices[w])

        if lowlink[v] == indices[v]:
            scc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                scc.append(w)
                if w == v:
                    break
            sccs.append(scc)

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)
    return sccs
```

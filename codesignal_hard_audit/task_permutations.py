"""
Solution for: permutations
"""

### Code Review & Audit

#### Issues Identified in Provided Code:
1. **Inefficient Slicing (`remaining[:i] + remaining[i+1:]`)**: In each recursive step, array slicing creates new sublists, leading to excessive memory allocation and $O(N)$ overhead per recursive call.
2. **Standard Library Utilization**: Python's standard library provides `itertools.permutations`, which is implemented in C and executes significantly faster than pure Python recursion.

---

### Optimized Python 3 Solution

#### Option 1: Idiomatic Python (Recommended for Production / Standard Library)

```python
from itertools import permutations


def solution(nums: list[int]) -> list[list[int]]:
    """Generates all possible permutations of a list of distinct integers using itertools.

    Time Complexity: O(N * N!) where N is the length of nums (N! permutations, each of length N).
    Space Complexity: O(N * N!) to store and return the generated permutations.
    """
    return [list(p) for p in permutations(nums)]
```

---

#### Option 2: Pure Backtracking (In-Place Swapping - No External Imports)

If standard library functions like `itertools` are restricted, an in-place swapping backtracking approach eliminates intermediate list allocations:

```python
def solution(nums: list[int]) -> list[list[int]]:
    """Generates all possible permutations using in-place backtracking.

    Time Complexity: O(N * N!) where N is the length of nums.
    Space Complexity: O(N) auxiliary recursion stack space (excluding output space O(N * N!)).
    """
    result: list[list[int]] = []

    def backtrack(first: int = 0) -> None:
        if first == len(nums):
            result.append(nums[:])
            return
        for i in range(first, len(nums)):
            nums[first], nums[i] = nums[i], nums[first]
            backtrack(first + 1)
            nums[first], nums[i] = nums[i], nums[first]

    backtrack()
    return result
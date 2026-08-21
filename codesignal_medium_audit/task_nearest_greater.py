"""
Solution for: nearest_greater
"""

Here is the audited and optimized Python 3 solution for the **Nearest Greater** task.

### Optimized Python 3 Solution

```python
def solution(a: list[int]) -> list[int]:
    """
    Finds the index of the nearest strictly greater element for each element in 'a'.
    In case of a distance tie between left and right candidates, prefers the left candidate.

    Time Complexity: O(N) - Two linear scans where each element is pushed and popped 
                     from the monotonic stack at most once per pass.
    Space Complexity: O(N) - Requires O(N) auxiliary space for the 'right' lookup 
                      array and the monotonic stack.
    """
    n = len(a)
    if n == 0:
        return []

    # Step 1: Find nearest strictly greater element to the right for each index
    right = [-1] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and a[stack[-1]] <= a[i]:
            stack.pop()
        if stack:
            right[i] = stack[-1]
        stack.append(i)

    # Step 2: Find nearest strictly greater element to the left and compute final result
    ans = [-1] * n
    stack.clear()
    for i in range(n):
        while stack and a[stack[-1]] <= a[i]:
            stack.pop()

        l = stack[-1] if stack else -1
        r = right[i]

        # Select closest index (preferring left on tie)
        if l != -1 and r != -1:
            ans[i] = l if (i - l) <= (r - i) else r
        elif l != -1:
            ans[i] = l
        else:
            ans[i] = r

        stack.append(i)

    return ans
```

### Key Optimizations & Improvements
1. **Memory Reduction:** Avoids allocating an additional `left` array by resolving left-side distances and constructing the final result in a single forward pass.
2. **Direct Monotonic Lookup:** Uses monotonic stacks to directly store indices of candidates rather than multiple conditional back-pop operations.
3. **Clean Edge Case Handling:** Naturally handles duplicates (strict inequality `<=`), empty inputs, single-element arrays, and ties seamlessly.
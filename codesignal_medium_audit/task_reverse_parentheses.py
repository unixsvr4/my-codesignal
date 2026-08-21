"""
Solution for: reverse_parentheses
"""

Here is the code audit and the optimized $O(N)$ solution for the **Reverse Parentheses** task.

---

### Audit Summary
The provided baseline solution works correctly but has a worst-case time complexity of **$O(N^2)$** (e.g., deeply nested parentheses like `((((...))))`), as characters are repeatedly popped, reversed, and pushed back onto the stack.

By precomputing matching parenthesis pairs, we can solve this problem in **$O(N)$ time** and **$O(N)$ space** using a two-pass "wormhole / teleporter" algorithm:
1. **First Pass**: Record the matching index for every `(` and `)` using a stack.
2. **Second Pass**: Traverse the string. Whenever a parenthesis `(` or `)` is encountered, jump directly to its matching pair index and invert the traversal direction (`direction = -direction`).

---

### Optimized Python 3 Solution

```python
def solution(s: str) -> str:
    """
    Reverses substrings inside every pair of matching parentheses.

    Time Complexity: O(N)
        Where N is the length of string s. Precomputing parenthesis pairs takes O(N) 
        time, and the traversal visits each index a constant number of times.

    Space Complexity: O(N)
        O(N) auxiliary space for the `pair` dictionary, stack, and result array.
    """
    n = len(s)
    pair = {}
    stack = []

    # Step 1: Record matching parenthesis pairs
    for i, char in enumerate(s):
        if char == '(':
            stack.append(i)
        elif char == ')':
            j = stack.pop()
            pair[i] = j
            pair[j] = i

    # Step 2: Traverse string with dynamic directional jumps
    res = []
    i = 0
    direction = 1

    while i < n:
        if s[i] in '()':
            i = pair[i]
            direction = -direction
        else:
            res.append(s[i])
        i += direction

    return "".join(res)
```
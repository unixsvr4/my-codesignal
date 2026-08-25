"""
Solution for: longest_valid_parentheses
"""

Here is the code audit and the optimized Python 3 solution for **Task 61: Longest Valid Parentheses**.

### Audit & Optimization Analysis
- **Reference Solution**: Uses a single-pass stack-based approach with $O(n)$ Time Complexity and $O(n)$ Space Complexity.
- **Optimized Solution**: We can reduce the auxiliary space complexity to $O(1)$ while keeping time complexity at $O(n)$ by using a two-pass algorithm (left-to-right and right-to-left counter tracking).

---

### Optimized Python 3 Solution

```python
def solution(s: str) -> int:
    """Calculates the length of the longest valid (well-formed) parentheses substring.

    Time Complexity:
        O(n) - Two linear scans of the string of length n.
    
    Space Complexity:
        O(1) - Uses only a constant number of integer counter variables.

    :param s: Input string containing characters '(' and ')'
    :return: Length of the longest valid parentheses substring
    """
    max_len = 0
    left = right = 0

    # Pass 1: Scan from left to right
    for char in s:
        if char == '(':
            left += 1
        else:
            right += 1

        if left == right:
            max_len = max(max_len, 2 * right)
        elif right > left:
            left = right = 0

    left = right = 0

    # Pass 2: Scan from right to left
    for char in reversed(s):
        if char == '(':
            left += 1
        else:
            right += 1

        if left == right:
            max_len = max(max_len, 2 * left)
        elif left > right:
            left = right = 0

    return max_len
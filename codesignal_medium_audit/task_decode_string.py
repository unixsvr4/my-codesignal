"""
Solution for: decode_string
"""

### QA Audit Summary
* **Correctness**: The provided iterative stack-based approach is correct and handles arbitrarily nested bracket structures as well as multi-digit multipliers correctly.
* **Efficiency**: Time complexity is $O(N)$, where $N$ is the length of the fully decoded string. Space complexity is $O(M)$, where $M$ is the maximum depth of nested brackets plus the storage for intermediate strings.
* **Code Cleanliness**: The implementation is clean and readable. Adding type hints and docstrings enhances maintainability in an enterprise repository setting.

---

### Optimized Python 3 Solution

```python
def solution(s: str) -> str:
    """
    Decodes a string encoded with the pattern `k[encoded_string]`, where 
    `encoded_string` inside the square brackets is repeated exactly `k` times.

    Time Complexity: O(N) where N is the length of the decoded string. Each 
                    character is processed and constructed proportionally to 
                    the output length.
    Space Complexity: O(K + N) where K is the maximum nesting depth of 
                     brackets (stack size) and N is the decoded string length.
    """
    stack: list[tuple[str, int]] = []
    curr_str: str = ""
    curr_num: int = 0

    for char in s:
        if char.isdigit():
            curr_num = curr_num * 10 + int(char)
        elif char == '[':
            stack.append((curr_str, curr_num))
            curr_str = ""
            curr_num = 0
        elif char == ']':
            prev_str, repeat_count = stack.pop()
            curr_str = prev_str + curr_str * repeat_count
        else:
            curr_str += char

    return curr_str
```
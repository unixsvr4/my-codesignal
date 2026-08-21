"""
Solution for: message_from_binary_code
"""

### Task Audit Summary

* **Task Name:** Message From Binary Code
* **Category:** String Manipulation / Bit Parsing
* **Audit Result:** **PASSED** — The logic is straightforward, robust, and correctly relies on standard Python string slicing and built-in type conversions (`int(..., 2)` and `chr(...)`).
* **Performance Assessment:** The generator expression with `str.join()` avoids creating intermediate lists in memory, ensuring optimal memory usage and execution speed.

---

### Optimized Python 3 Solution

```python
def solution(code: str) -> str:
    """
    Decodes an 8-bit ASCII binary string into its corresponding text message.

    Time Complexity: O(n), where n is the length of the input string `code`.
                     Iterating in steps of 8 and converting each 8-bit slice
                     takes constant time per block.
    Space Complexity: O(n), required to construct and store the resulting 
                      decoded string of length n / 8.
    """
    return "".join(chr(int(code[i : i + 8], 2)) for i in range(0, len(code), 8))
```
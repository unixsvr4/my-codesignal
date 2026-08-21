"""
Solution for: pages_numbering_with_ink
"""

### Code Audit & QA Report

#### Audit Summary & Bug Identification
1. **Incorrect Return Value**: The reference implementation returns `pages` (the total count of printed pages). The CodeSignal specification for *Pages Numbering With Ink* requires returning the **last page number printed**.
2. **Efficiency**: The original iterative implementation processes pages one by one ($O(N)$ time complexity). While acceptable for small constraints, processing in **digit-length blocks** reduces the complexity to $O(\log_{10} N)$, making the solution scalable for arbitrarily large page bounds.

---

### Optimized Python 3 Solution

```python
def solution(current: int, numberOfDigits: int) -> int:
    """
    Calculates the last page number printed using available ink.

    Processes page numbers in contiguous blocks of equal digit lengths 
    to achieve logarithmic time complexity.

    Time Complexity: O(log10(MAX_PAGE)) - Number of iterations is bounded by 
                     the number of digits of the target page.
    Space Complexity: O(1) - Uses a constant amount of auxiliary memory.

    :param current: The starting page number.
    :param numberOfDigits: Total units of ink available (1 digit = 1 unit).
    :return: The last page number successfully printed.
    """
    while numberOfDigits > 0:
        digits_per_page = len(str(current))
        next_magnitude_limit = 10 ** digits_per_page
        
        # Total pages available in the current digit-length range
        pages_in_block = next_magnitude_limit - current
        ink_needed_for_block = pages_in_block * digits_per_page

        if numberOfDigits >= ink_needed_for_block:
            numberOfDigits -= ink_needed_for_block
            current = next_magnitude_limit
        else:
            # Print as many full pages as remaining ink allows in this block
            printed_pages = numberOfDigits // digits_per_page
            if printed_pages == 0:
                break
            return current + printed_pages - 1

    return current - 1
```

---

### Complexity Analysis

- **Time Complexity:** $\mathcal{O}(\log_{10}(\text{target\_page}))$. Instead of looping through every individual page number, the algorithm jumps by digit ranges ($1..9$, $10..99$, $100..999$, etc.). For inputs up to $10^{18}$, this executes in under 20 operations.
- **Space Complexity:** $\mathcal{O}(1)$ auxiliary space as it only updates scalar variables.
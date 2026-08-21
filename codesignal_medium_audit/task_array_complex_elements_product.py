"""
Solution for: array_complex_elements_product
"""

Here is the optimized and clean Python 3 solution for the task.

### Python 3 Solution

```python
def solution(real: list[int], imag: list[int]) -> list[int]:
    """Calculates the product of a sequence of complex numbers.

    Iterates through paired real and imaginary parts using exact integer
    arithmetic to avoid floating-point precision loss.

    Time Complexity: O(N), where N is the length of the input lists.
    Space Complexity: O(1) auxiliary space.

    :param real: List of real parts of the complex numbers.
    :param imag: List of imaginary parts of the complex numbers.
    :return: A list [real_product, imag_product] representing the total product.
    """
    res_real, res_imag = 1, 0

    for r, i in zip(real, imag):
        res_real, res_imag = (
            res_real * r - res_imag * i,
            res_real * i + res_imag * r,
        )

    return [res_real, res_imag]
```

### Key Highlights & Audit Notes
1. **Precision & Correctness**: Uses native integer multiplication `(a + bi)(c + di) = (ac - bd) + (ad + bc)i`. This avoids using float-based built-ins (`complex`), preventing loss of precision with large numbers ($>2^{53}$).
2. **Efficiency**: Executes in a single linear pass ($O(N)$ time) with constant auxiliary memory ($O(1)$ space).
3. **Simultaneous Assignment**: Evaluates both the new real and imaginary components in a single tuple assignment, eliminating the need for temporary variables (`new_real`, `new_imag`).
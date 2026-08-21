"""
Solution for: rectangle_rotation
"""

Here is the optimized, clean Python 3 solution for the **Rectangle Rotation** task.

### Method Explanation

When a rectangle centered at the origin is rotated by $45^\circ$, any point $(x, y)$ in the coordinate system transforms under a $45^\circ$ rotation into the system $(u, v)$ where:
$$u = x + y \quad \text{and} \quad v = y - x$$

For $(x, y)$ to be an integer coordinate point, $u$ and $v$ must both be integers and must share the same parity (both must be even, or both must be odd) because $2y = u + v$.

The point $(x, y)$ lies strictly inside the rotated rectangle if and only if:
$$|u| < \frac{a}{\sqrt{2}} \quad \text{and} \quad |v| < \frac{b}{\sqrt{2}}$$

Since $a/\sqrt{2}$ and $b/\sqrt{2}$ are never integers for integer side lengths, we can determine the maximum integer bounds $u_{\text{max}} = \lfloor a / \sqrt{2} \rfloor$ and $v_{\text{max}} = \lfloor b / \sqrt{2} \rfloor$. We then sum the valid combinations of $(u, v)$ where both coordinates are even and where both are odd.

### Python 3 Solution

```python
import math

def solution(a: int, b: int) -> int:
    """
    Calculates the number of integer points strictly inside a rectangle 
    of dimensions a x b rotated 45 degrees around its center.

    Time Complexity: O(1) - Constant time arithmetic operations.
    Space Complexity: O(1) - Constant space usage.
    """
    # Calculate upper bounds for transformed coordinates
    u_max = int(a / math.sqrt(2))
    v_max = int(b / math.sqrt(2))

    # Count of even integer values in [-u_max, u_max] and [-v_max, v_max]
    u_even = 2 * (u_max // 2) + 1
    v_even = 2 * (v_max // 2) + 1

    # Count of odd integer values in [-u_max, u_max] and [-v_max, v_max]
    u_odd = 2 * ((u_max + 1) // 2)
    v_odd = 2 * ((v_max + 1) // 2)

    # Valid points require u and v to have the same parity
    return (u_even * v_even) + (u_odd * v_odd)
```

### Complexity
- **Time Complexity:** $\mathcal{O}(1)$ because the calculation performs a constant number of floating-point division and integer arithmetic steps regardless of $a$ and $b$.
- **Space Complexity:** $\mathcal{O}(1)$ as only a few primitive integer variables are allocated.
"""
Solution for: minimum_on_stack
"""

### Code Audit & Task Review

#### Findings in Provided Starter Snippet
1. **Synchronization Overhead:** Maintaining two separate lists (`stack` and `min_stack`) requires explicit conditional sync logic on `pop()`. If duplicates are handled incorrectly or edge cases occur (e.g., empty stack access), the stacks can easily get out of sync.
2. **Missing Edge-Case Safety:** Modern enterprise backend implementations require defensive exception handling (e.g., popping or querying `min` on an empty stack).
3. **Memory Overhead:** A combined `(value, current_minimum)` single-stack representation simplifies list operations to a single array access, reduces reference overhead, and eliminates conditional synchronization bugs.

---

### Production-Ready Python 3 Solution

Here is the clean, fully-typed Python 3 implementation of the `MinStack` class, followed by a command-parsing function `solution()` typical for CodeSignal task runners.

```python
class MinStack:
    """
    A stack data structure that supports standard push, pop, top,
    and retrieving the minimum element in O(1) time.
    """

    def __init__(self) -> None:
        # Each element in _stack is a tuple: (value, current_min_at_this_depth)
        self._stack: list[tuple[int, int]] = []

    def push(self, x: int) -> None:
        """
        Pushes element x onto the stack.

        Time Complexity: O(1) amortized
        Space Complexity: O(1)
        """
        current_min = min(x, self._stack[-1][1]) if self._stack else x
        self._stack.append((x, current_min))

    def pop(self) -> int:
        """
        Removes and returns the element on top of the stack.

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if not self._stack:
            raise IndexError("pop from empty MinStack")
        return self._stack.pop()[0]

    def top(self) -> int:
        """
        Retrieves the top element of the stack without removing it.

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if not self._stack:
            raise IndexError("top from empty MinStack")
        return self._stack[-1][0]

    def get_min(self) -> int:
        """
        Retrieves the minimum element in the stack.

        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if not self._stack:
            raise IndexError("get_min from empty MinStack")
        return self._stack[-1][1]


def solution(operations: list[str]) -> list[int]:
    """
    Executes a sequence of stack operations ('push x', 'pop', 'min') and returns
    the list of results corresponding to each 'min' query.

    Time Complexity: O(N) where N is the total number of operations.
    Space Complexity: O(N) auxiliary space to hold stack state and output array.
    """
    min_stack = MinStack()
    min_outputs: list[int] = []

    for op in operations:
        if op.startswith("push"):
            _, val_str = op.split()
            min_stack.push(int(val_str))
        elif op == "pop":
            min_stack.pop()
        elif op == "min":
            min_outputs.append(min_stack.get_min())

    return min_outputs
```

---

### Complexity Analysis

- **`push(x)`**: **$\mathcal{O}(1)$** time, **$\mathcal{O}(1)$** space allocation. Computes the minimum inline and pushes `(x, min)` in constant time.
- **`pop()`**: **$\mathcal{O}(1)$** time, **$\mathcal{O}(1)$** space. Pops the top tuple directly.
- **`get_min()`**: **$\mathcal{O}(1)$** time, **$\mathcal{O}(1)$** space. Inspects the second element of the top tuple.
- **Overall Space Complexity**: **$\mathcal{O}(N)$** total memory allocated where $N$ is the maximum depth of the stack.
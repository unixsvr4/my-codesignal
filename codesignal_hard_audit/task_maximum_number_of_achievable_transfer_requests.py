"""
Solution for: maximum_number_of_achievable_transfer_requests
"""

Here is the optimized Python 3 solution for the task **Maximum Number of Achievable Transfer Requests**.

### Optimized Python 3 Solution

```python
def solution(n: int, requests: list[list[int]]) -> int:
    """
    Calculates the maximum number of achievable transfer requests such that
    the net change of people in every building is zero.

    Time Complexity: O(2^M) worst-case, where M <= len(requests) is the number of 
                     non-self-loop requests. Branch-and-bound pruning and self-loop
                     filtering drastically reduce the actual search space.
    Space Complexity: O(N + M) due to recursion stack depth and balance array.
    """
    # Self-loops (fromi == toi) have a net balance change of zero and can always be accepted.
    filtered_requests = []
    self_loops = 0
    for fr, to in requests:
        if fr == to:
            self_loops += 1
        else:
            filtered_requests.append((fr, to))

    m = len(filtered_requests)
    balance = [0] * n
    zero_count = n  # Tracks the number of buildings with net zero balance
    max_achievable = 0

    def backtrack(idx: int, count: int) -> None:
        nonlocal max_achievable, zero_count

        # Prune branches that cannot possibly beat current best score
        if count + (m - idx) <= max_achievable:
            return

        if idx == m:
            if zero_count == n:
                max_achievable = max(max_achievable, count)
            return

        fr, to = filtered_requests[idx]

        # --- Option 1: Include request idx ---
        # Apply fr change (-1)
        if balance[fr] == 0:
            zero_count -= 1
        balance[fr] -= 1
        if balance[fr] == 0:
            zero_count += 1

        # Apply to change (+1)
        if balance[to] == 0:
            zero_count -= 1
        balance[to] += 1
        if balance[to] == 0:
            zero_count += 1

        backtrack(idx + 1, count + 1)

        # Backtrack to change
        if balance[to] == 0:
            zero_count -= 1
        balance[to] -= 1
        if balance[to] == 0:
            zero_count += 1

        # Backtrack fr change
        if balance[fr] == 0:
            zero_count -= 1
        balance[fr] += 1
        if balance[fr] == 0:
            zero_count += 1

        # --- Option 2: Skip request idx ---
        backtrack(idx + 1, count)

    backtrack(0, 0)
    return max_achievable + self_loops
```

---

### Audit & Optimization Highlights

1. **Pre-processing Self-Loops**: Requests where `fromi == toi` do not affect the net balance of any building. We isolate these directly in $O(M)$ time, reducing the exponent size in the backtracking tree.
2. **Branch-and-Bound Pruning**: The condition `if count + (m - idx) <= max_achievable: return` terminates recursive branches early if even taking all remaining requests cannot exceed the current maximum found.
3. **$O(1)$ Balance Validation**: Instead of scanning the entire balance array (`all(b == 0 for b in balance)`) at leaf nodes, we track `zero_count` dynamically as balances change.
"""
Solution for: couples_holding_hands
"""

### Quality Assurance Audit Summary

- **Correctness & Logic:** The original greedy algorithm correctly identifies each couple's ideal partner using bitwise XOR (`person ^ 1`) and performs necessary swaps. The greedy strategy works because resolving a pair immediately never impairs future optimal choices (equivalent to finding connected components in a cycle graph).
- **Optimization:** Replacing the dynamic dictionary lookup (`pos = {...}`) with a fixed-size Python list (`pos = [0] * n`) optimizes index-lookup overhead and memory allocation, taking full advantage of the contiguous $0 \dots 2N-1$ element range.
- **Code Standards:** Added strict type annotations, standard PEP 8 formatting, and clear docstrings specifying $O(N)$ time and space complexity.

---

### Optimized Python 3 Solution

```python
def solution(row: list[int]) -> int:
    """
    Calculates the minimum number of swaps needed to seat all couples side-by-side.

    Time Complexity: O(N) where N is the total number of people (len(row)).
                     Each seat index is visited once, and swaps take O(1) time.
    Space Complexity: O(N) to store the position index array for fast lookups.

    :param row: List of integers where couples are represented by (2k, 2k+1).
    :return: Minimum swaps required.
    """
    n = len(row)
    # Fast direct-index lookup map for position of each person
    pos = [0] * n
    for i, person in enumerate(row):
        pos[person] = i

    swaps = 0

    for i in range(0, n, 2):
        first_person = row[i]
        partner = first_person ^ 1  # 2k <-> 2k+1 pair mapping

        if row[i + 1] != partner:
            # Index where the partner is currently sitting
            partner_idx = pos[partner]
            current_neighbor = row[i + 1]

            # Perform seat swap
            row[i + 1], row[partner_idx] = partner, current_neighbor

            # Update position lookup table for swapped person
            pos[current_neighbor] = partner_idx
            pos[partner] = i + 1

            swaps += 1

    return swaps
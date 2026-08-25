"""
Solution for: combination_sum
"""

### Quality Assurance Audit & Analysis

1. **Input Side-Effects**: The initial implementation used `candidates.sort()`, which mutates the original list argument in place. To adhere to functional purity and avoid unexpected side-effects in caller contexts, `sorted(candidates)` should be used instead.
2. **Readability & Formatting**: Incorporating PEP 8 type hints and clean parameter naming improves maintainability in standard enterprise backend services.
3. **Pruning Optimization**: The sorting step enables $O(1)$ early termination (`candidate > remaining`), efficiently pruning subtrees that exceed the target.

---

### Optimized Python 3 Solution

```python
def solution(candidates: list[int], target: int) -> list[list[int]]:
    """
    Finds all unique combinations in `candidates` that sum to `target`.
    Each candidate number may be reused an unlimited number of times.

    Time Complexity: O(N^(T / M)), where N is the number of candidates, T is the target,
                     and M is the minimal candidate value.
    Space Complexity: O(T / M) recursion stack depth and current path storage.

    :param candidates: List of distinct positive integers.
    :param target: Target sum integer.
    :return: List of valid combinations summing to target.
    """
    sorted_candidates = sorted(candidates)
    results: list[list[int]] = []

    def backtrack(start_index: int, remaining: int, current_path: list[int]) -> None:
        if remaining == 0:
            results.append(list(current_path))
            return

        for i in range(start_index, len(sorted_candidates)):
            candidate = sorted_candidates[i]
            
            # Prune remaining search space since candidates are sorted
            if candidate > remaining:
                break

            current_path.append(candidate)
            # Pass `i` as start_index to allow unlimited reuse of the same element
            backtrack(i, remaining - candidate, current_path)
            current_path.pop()

    backtrack(0, target, [])
    return results
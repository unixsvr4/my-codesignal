"""
Solution for: alien_dictionary
"""

Here is the code audit and the optimized Python 3 solution for the **Alien Dictionary** task.

### Code Audit & Key Improvements
1. **Lexicographical Tie-Breaking**: The task specifically asks for the *smallest in lexicographical order* among all valid topological sorts. Using a standard queue (`deque`) processes nodes in discovery order, which does not guarantee standard lexicographical sorting when tie-breaking between nodes with an in-degree of `0`. Replacing `deque` with a **min-heap** (`heapq`) ensures that whenever multiple characters are eligible (in-degree `0`), the smallest character in standard English alphabetical order is chosen first.
2. **Type Hints & Clean Structure**: Added concise docstrings, clean variable naming, and type annotations for production readability and QA compliance.

---

### Optimized Python 3 Solution

```python
import heapq
from collections import defaultdict


def solution(words: list[str]) -> str:
    """Finds the lexicographically smallest valid alien alphabet order from sorted words.

    Time Complexity: O(C) where C is the total number of characters across all words.
                     Building the graph takes O(C). Kahn's algorithm with a min-heap
                     takes O(V log V) where V is the number of unique characters (V <= 26),
                     making V log V a constant O(1) operation.

    Space Complexity: O(1) auxiliary space (or O(V + E)), bounded by the fixed alphabet
                      size of 26 letters.
    """
    adj = defaultdict(set)
    in_degree = {c: 0 for word in words for c in word}

    # Build adjacency graph and calculate in-degrees
    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        min_len = min(len(w1), len(w2))

        # Invalid prefix order (e.g., "apple" before "app")
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
            return ""

        for j in range(min_len):
            if w1[j] != w2[j]:
                if w2[j] not in adj[w1[j]]:
                    adj[w1[j]].add(w2[j])
                    in_degree[w2[j]] += 1
                break

    # Min-heap ensures lexicographically smallest order among valid choices
    heap = [char for char, deg in in_degree.items() if deg == 0]
    heapq.heapify(heap)

    result = []
    while heap:
        curr = heapq.heappop(heap)
        result.append(curr)

        for neighbor in adj[curr]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                heapq.heappush(heap, neighbor)

    # Return result if topological sort includes all unique characters; else cycle exists
    return "".join(result) if len(result) == len(in_degree) else ""
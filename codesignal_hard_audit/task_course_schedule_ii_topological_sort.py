"""
Solution for: course_schedule_ii_topological_sort
"""

### Quality Assurance Audit Summary

1. **Algorithm & Correctness**: 
   - Kahn's algorithm (BFS-based topological sort) is the ideal approach for this problem as it directly detects cycles while constructing a valid topological order.
   - Correctly models prerequisite relationships (`b -> a` where `b` is the prerequisite for `a`).

2. **Optimization & Performance**:
   - **Graph Representation**: Replacing `collections.defaultdict(list)` with a pre-allocated fixed-size list of lists (`[[] for _ in range(numCourses)]`) eliminates dictionary hash-lookup overhead and minimizes memory allocation footprint.
   - **Queue Overhead**: Utilizing `collections.deque` ensures $O(1)$ amortized time for `popleft` operations.

3. **Code Quality**:
   - Explicit type hints (`numCourses: int`, `prerequisites: list[list[int]]`) improve static analysis and clarity within enterprise codebases.
   - Clear variable naming (`adj`, `in_degree`, `src`, `dest`) enhances readability.

---

### Optimized Python 3 Solution

```python
from collections import deque


def solution(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Finds a valid course ordering using Kahn's algorithm for Topological Sorting.

    Time Complexity:  O(V + E) - where V = numCourses and E = len(prerequisites).
                      Each course and prerequisite edge is processed at most once.
    Space Complexity: O(V + E) - to store the adjacency list, in-degree counts, 
                      and BFS queue.

    :param numCourses: Total number of courses labeled from 0 to numCourses - 1.
    :param prerequisites: List of prerequisite pairs [course, prerequisite].
    :return: A list representing a valid course ordering, or [] if a cycle exists.
    """
    # Build graph using fixed-size list of lists for optimal memory overhead
    adj = [[] for _ in range(numCourses)]
    in_degree = [0] * numCourses

    for dest, src in prerequisites:
        adj[src].append(dest)
        in_degree[dest] += 1

    # Queue contains all nodes with 0 in-degree (no remaining prerequisites)
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    order = []

    while queue:
        curr = queue.popleft()
        order.append(curr)

        for neighbor in adj[curr]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Return order if all courses were visited (no cycle); otherwise return empty list
    return order if len(order) == numCourses else []
"""
Solution for: the_skyline_problem
"""

### Audit & Review

1. **Unused Imports & Dead Code**: The provided solution imports `defaultdict` from `collections` and initializes `active = defaultdict(int)`, but never uses it.
2. **Correctness & Edge Handling**: The event sorting key `(x, neg_h, end)` effectively handles all overlap and ordering edge cases:
   - When multiple buildings start at the same $x$, taller buildings (more negative `neg_h`) are processed first.
   - Start events (`neg_h < 0`) are processed before end events (`neg_h = 0`) at the same $x$.
   - Baseline ground elevation `(0, float('inf'))` ensures the heap is never empty and handles return to ground level ($0$).
3. **Efficiency**: Pushing/popping each building at most once into a max-heap yields an optimal $O(N \log N)$ time complexity.

---

### Clean Python 3 Solution

```python
import heapq

def solution(buildings):
    """
    Computes the keypoints that define the skyline contour of given buildings.

    Time Complexity:
        O(N log N), where N is the number of buildings.
        Sorting 2N events takes O(N log N) time. Each building is pushed to and
        popped from the heap at most once, taking O(N log N) overall.

    Space Complexity:
        O(N), required to store the event list and active heap elements.
    """
    if not buildings:
        return []

    # Generate events: (x_coord, -height, end_x)
    # - Start event: (left, -height, right)
    # - End event:   (right, 0, 0)
    events = []
    for left, right, height in buildings:
        events.append((left, -height, right))
        events.append((right, 0, 0))

    # Sort events by x coordinate, then by negative height
    events.sort()

    result = []
    # Max-heap storing (-height, end_x); initialize with ground baseline
    heap = [(0, float('inf'))]

    for x, neg_h, end in events:
        # Lazily remove buildings that end at or before current x
        while heap[0][1] <= x:
            heapq.heappop(heap)

        # Push new building start event to max-heap
        if neg_h < 0:
            heapq.heappush(heap, (neg_h, end))

        curr_height = -heap[0][0]

        # Record keypoint if there is a change in skyline height
        if not result or result[-1][1] != curr_height:
            result.append([x, curr_height])

    return result
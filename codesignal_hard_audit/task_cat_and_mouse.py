"""
Solution for: cat_and_mouse
"""

Here is the optimized, production-ready Python 3 solution for the **Cat and Mouse** task.

### Method Explanation

The problem can be modeled as a game on a directed graph of game states `(mouse_pos, cat_pos, turn)`. 
A standard DFS/memoization approach with depth limits can fail or give incorrect results when handling cycle states (draws). 

Instead, we use **Retrograde Analysis (BFS starting from terminal states)**:
1. **State Space**: A state is represented by `(m, c, turn)`, where `turn = 0` is the Mouse's turn and `turn = 1` is the Cat's turn.
2. **Terminal States**:
   - `(0, c, turn)` $\rightarrow$ Mouse wins (`1`)
   - `(i, i, turn)` for $i > 0$ $\rightarrow$ Cat wins (`2`)
3. **Backwards Propagation**:
   - We initialize all terminal states into a queue.
   - For each popped state, we inspect its predecessor states.
   - If a player can make a move from a predecessor state into a state where they win, that predecessor state is immediately marked as a win for that player.
   - If a move leads to a losing state for the current player, we decrement the out-degree (available moves) of the predecessor state. If all available moves lead to a loss, the predecessor state is marked as a loss.
4. **Draws**: Any state that remains uncolored (`0`) after BFS completion represents a draw.

### Python 3 Solution

```python
from collections import deque

def solution(graph: list[list[int]]) -> int:
    """
    Determines the outcome of the Cat and Mouse game assuming optimal play.

    Time Complexity: O(N * E), where N is the number of nodes and E is the number of edges.
                     Each of the O(N^2) states is processed, iterating over degree transitions.
    Space Complexity: O(N^2) to store state colors and move degrees.
    """
    n = len(graph)
    # color[m][c][turn]: 0 = DRAW, 1 = MOUSE_WIN, 2 = CAT_WIN
    color = [[[0] * 2 for _ in range(n)] for _ in range(n)]
    degree = [[[0] * 2 for _ in range(n)] for _ in range(n)]

    # Initialize degrees for each state (m, c, turn)
    for m in range(n):
        for c in range(n):
            degree[m][c][0] = len(graph[m])
            degree[m][c][1] = sum(1 for nei in graph[c] if nei != 0)

    q = deque()

    # Enqueue all terminal states
    for i in range(1, n):
        for turn in range(2):
            # Mouse reaches node 0 -> Mouse wins
            color[0][i][turn] = 1
            q.append((0, i, turn, 1))

            # Cat catches Mouse -> Cat wins
            color[i][i][turn] = 2
            q.append((i, i, turn, 2))

    # Retrograde Analysis BFS
    while q:
        m, c, turn, res = q.popleft()

        if m == 1 and c == 2 and turn == 0:
            return res

        # Generate predecessor states
        if turn == 0:
            # Current state is Mouse's turn -> predecessor was Cat's move (pc -> c)
            for pc in graph[c]:
                if pc == 0:
                    continue
                if color[m][pc][1] == 0:
                    if res == 2:
                        # Cat can win by moving to c
                        color[m][pc][1] = 2
                        q.append((m, pc, 1, 2))
                    else:
                        # Mouse win state; Cat avoids this move if possible
                        degree[m][pc][1] -= 1
                        if degree[m][pc][1] == 0:
                            color[m][pc][1] = 1
                            q.append((m, pc, 1, 1))
        else:
            # Current state is Cat's turn -> predecessor was Mouse's move (pm -> m)
            for pm in graph[m]:
                if color[pm][c][0] == 0:
                    if res == 1:
                        # Mouse can win by moving to m
                        color[pm][c][0] = 1
                        q.append((pm, c, 0, 1))
                    else:
                        # Cat win state; Mouse avoids this move if possible
                        degree[pm][c][0] -= 1
                        if degree[pm][c][0] == 0:
                            color[pm][c][0] = 2
                            q.append((pm, c, 0, 2))

    return color[1][2][0]
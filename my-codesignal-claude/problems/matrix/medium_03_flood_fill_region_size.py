"""
Problem: Largest Connected Region
Category: Matrix | Difficulty: Medium

Given a 2D grid of 0s and 1s, find the size of the largest group of
connected 1s, where connectivity is up/down/left/right (not diagonal).
Return 0 if there are no 1s.

Example:
Input: [
    [1, 1, 0, 0],
    [1, 0, 0, 1],
    [0, 0, 1, 1],
]
Output: 3
Explanation: both the top-left group {(0,0),(0,1),(1,0)} and the
bottom-right group {(1,3),(2,2),(2,3)} have 3 connected 1s, which ties
for the largest region size.
"""


def solve(grid):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(grid):
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    best = 0

    for start_r in range(rows):
        for start_c in range(cols):
            if grid[start_r][start_c] != 1 or visited[start_r][start_c]:
                continue

            size = 0
            stack = [(start_r, start_c)]
            visited[start_r][start_c] = True
            while stack:
                r, c = stack.pop()
                size += 1
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols
                            and grid[nr][nc] == 1 and not visited[nr][nc]):
                        visited[nr][nc] = True
                        stack.append((nr, nc))
            best = max(best, size)

    return best


if __name__ == "__main__":
    grid1 = [
        [1, 1, 0, 0],
        [1, 0, 0, 1],
        [0, 0, 1, 1],
    ]
    assert _reference(grid1) == 3
    assert _reference([[0, 0], [0, 0]]) == 0
    assert _reference([[1]]) == 1
    print("All reference checks passed.")

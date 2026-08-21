"""
Problem: One Step Of Life
Category: Simulation | Difficulty: Medium

Given a 2D grid of 0s (dead) and 1s (alive), compute the grid's state
after one step of Conway's Game of Life: any live cell with 2 or 3 live
neighbors (of its up to 8 surrounding cells) survives; any dead cell
with exactly 3 live neighbors becomes alive; every other cell is dead
in the next state. Return the new grid (do not mutate the input while
computing neighbor counts).

Example:
Input: [
    [0, 1, 0],
    [0, 1, 0],
    [0, 1, 0],
]
Output: [
    [0, 0, 0],
    [1, 1, 1],
    [0, 0, 0],
]
"""


def solve(grid):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(grid):
    rows, cols = len(grid), len(grid[0])
    new_grid = [[0] * cols for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            live_neighbors = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        live_neighbors += 1

            if grid[r][c] == 1:
                new_grid[r][c] = 1 if live_neighbors in (2, 3) else 0
            else:
                new_grid[r][c] = 1 if live_neighbors == 3 else 0

    return new_grid


if __name__ == "__main__":
    blinker = [
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
    ]
    assert _reference(blinker) == [
        [0, 0, 0],
        [1, 1, 1],
        [0, 0, 0],
    ]
    assert _reference([[0, 0], [0, 0]]) == [[0, 0], [0, 0]]
    assert _reference([[1]]) == [[0]]
    print("All reference checks passed.")

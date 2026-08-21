"""
claude-super-tricks.py

Quick-reference Python 3 idiom cheat sheet for timed coding assessments
(arrays, hash maps, log parsing, matrix manipulation, basic simulation).

Targets an established Python 3 runtime (3.8-style syntax only: no
match/case, no `X | Y` type unions, no walrus-heavy code). Run this file
top to bottom; every section is a minimal, self-checking demo.

    python3 claude-super-tricks.py
"""

from collections import defaultdict, Counter, deque
import heapq
import itertools
import re


# ---- 1. defaultdict: skip the "if key not in dict" boilerplate ----
# Under time pressure, `dict.setdefault` or manual `if key not in d` checks
# cost you keystrokes and a chance to typo a bug. defaultdict removes the
# branch entirely.
groups = defaultdict(list)
for word in ["bat", "tab", "eat", "tea", "cat"]:
    key = "".join(sorted(word))
    groups[key].append(word)
assert groups["abt"] == ["bat", "tab"]
print("1. defaultdict grouping ->", dict(groups))


# ---- 2. Counter: frequency tables in one line, plus most_common(k) ----
# Counter is a dict subclass built exactly for tallying; `.most_common(k)`
# saves you writing a manual sort-by-value step.
counts = Counter("abracadabra")
assert counts["a"] == 5
assert counts.most_common(2) == [("a", 5), ("b", 2)]
print("2. Counter ->", counts, "| top 2:", counts.most_common(2))


# ---- 3. deque: O(1) append/pop from BOTH ends ----
# list.pop(0) is O(n) because every remaining element shifts left.
# For BFS queues, sliding windows, or simulation buffers, use deque.
q = deque([1, 2, 3])
q.appendleft(0)
q.append(4)
assert q.popleft() == 0
assert list(q) == [1, 2, 3, 4]
print("3. deque as an O(1) queue ->", list(q))


# ---- 4. heapq: cheapest way to get a min-heap / top-k ----
# Python's heapq is a plain list kept in heap order — no custom class
# needed. heapq.nsmallest/nlargest beat a manual sort when you only need
# a handful of extreme values from a big collection.
nums = [5, 1, 9, 3, 7, 2]
heapq.heapify(nums)
smallest_three = heapq.nsmallest(3, nums)
assert smallest_three == [1, 2, 3]
print("4. heapq top-k ->", smallest_three)


# ---- 5. itertools: product / combinations / accumulate ----
# Hand-rolled nested loops for pairs/combos are slower to write AND
# easier to get wrong (off-by-one bounds). itertools.accumulate replaces
# a manual running-sum loop with prefix sums in one call.
pairs = list(itertools.product([1, 2], ["a", "b"]))
assert pairs == [(1, "a"), (1, "b"), (2, "a"), (2, "b")]

combos = list(itertools.combinations([1, 2, 3], 2))
assert combos == [(1, 2), (1, 3), (2, 3)]

prefix_sums = list(itertools.accumulate([1, 2, 3, 4]))
assert prefix_sums == [1, 3, 6, 10]
print("5. itertools ->", pairs, combos, prefix_sums)


# ---- 6. String building: ''.join(list) beats += in a loop ----
# str is immutable, so `s += chunk` in a loop reallocates a new string
# every iteration (O(n^2) total). Collect pieces in a list and join once.
pieces = []
for i in range(5):
    pieces.append(str(i))
fast_built = "".join(pieces)
assert fast_built == "01234"
print("6. ''.join() string build ->", fast_built)


# ---- 7. sorted(key=...) instead of writing a custom comparator ----
# A `key=` function is almost always simpler (and faster) than manual
# comparator logic, and it composes with tuples for multi-key sorts.
people = [("bob", 25), ("amy", 30), ("cam", 25)]
by_age_then_name = sorted(people, key=lambda p: (p[1], p[0]))
assert by_age_then_name == [("bob", 25), ("cam", 25), ("amy", 30)]
print("7. sorted(key=...) multi-key ->", by_age_then_name)


# ---- 8. enumerate: never hand-track an index counter ----
# `i = 0; for x in xs: ...; i += 1` is a bug waiting to happen if you
# forget the increment or add a `continue`. enumerate can't drift.
letters = ["a", "b", "c"]
indexed = [(i, ch) for i, ch in enumerate(letters) if i % 2 == 0]
assert indexed == [(0, "a"), (2, "c")]
print("8. enumerate ->", indexed)


# ---- 9. Fast stdin parsing patterns ----
# One-liners for the two most common assessment input shapes: a single
# line of space-separated ints, and N lines of ints.
raw_line = "10 20 30 40"
values = list(map(int, raw_line.split()))
assert values == [10, 20, 30, 40]

raw_lines = ["1 2", "3 4", "5 6"]
grid_from_lines = [list(map(int, line.split())) for line in raw_lines]
assert grid_from_lines == [[1, 2], [3, 4], [5, 6]]
print("9. fast parsing ->", values, grid_from_lines)


# ---- 10. Set algebra: &, |, -, ^ instead of manual loops ----
# Intersection/union/difference as loops with `if x in other_list` are
# both slower (O(n*m) with lists) and noisier than native set ops.
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
assert a & b == {3, 4}          # intersection
assert a | b == {1, 2, 3, 4, 5, 6}  # union
assert a - b == {1, 2}          # difference
assert a ^ b == {1, 2, 5, 6}    # symmetric difference
print("10. set algebra ->", a & b, a | b, a - b, a ^ b)


# ---- 11. List / dict comprehensions over manual append loops ----
# A comprehension is one expression the interviewer (and you, re-reading
# under time pressure) can scan in a glance, and it avoids an
# uninitialized-accumulator bug (`result = []` forgotten, etc.).
squares_of_evens = [x * x for x in range(10) if x % 2 == 0]
assert squares_of_evens == [0, 4, 16, 36, 64]

char_to_index = {ch: i for i, ch in enumerate("abcde")}
assert char_to_index["c"] == 2
print("11. comprehensions ->", squares_of_evens, char_to_index)


# ---- 12. zip(*matrix): transpose a matrix in one line ----
# Manual transpose needs a nested loop with careful index bounds.
# zip(*matrix) unpacks rows as separate iterables and re-zips them as
# columns — the classic one-liner transpose.
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = [list(row) for row in zip(*matrix)]
assert transposed == [[1, 4], [2, 5], [3, 6]]
print("12. zip(*matrix) transpose ->", transposed)


# ---- 13. Array slicing tricks ----
# `xs[::-1]` reverses without a manual loop; `xs[k:] + xs[:k]` rotates
# left by k in one expression; step slicing pulls every-nth element.
xs = [1, 2, 3, 4, 5]
assert xs[::-1] == [5, 4, 3, 2, 1]
k = 2
rotated_left = xs[k:] + xs[:k]
assert rotated_left == [3, 4, 5, 1, 2]
every_other = xs[::2]
assert every_other == [1, 3, 5]
print("13. slicing ->", xs[::-1], rotated_left, every_other)


# ---- 14. Log-parsing basics: str.split() and light regex ----
# Most "parse this log line" tasks only need split() with a maxsplit,
# or a small regex when the format has fixed punctuation.
log_line = "2026-08-21 14:03:11 ERROR db.connection timed out"
timestamp, level, rest = log_line.split(" ", 2)[0], log_line.split(" ")[2], log_line.split(" ", 3)[3]
assert level == "ERROR"

log_pattern = re.compile(r"^(\S+ \S+) (\w+) (.+)$")
m = log_pattern.match(log_line)
assert m.group(2) == "ERROR"
assert m.group(1) == "2026-08-21 14:03:11"
print("14. log parsing ->", "level:", level, "| regex groups:", m.groups())


# ---- 15. In-place matrix rotation (90 deg clockwise) ----
# transpose-then-reverse-each-row is the standard O(1)-extra-space
# 90-degree rotation trick — much faster to reason about under time
# pressure than manual index math (new[j][n-1-i] = old[i][j]).
def rotate_90_clockwise(mat):
    n = len(mat)
    for i in range(n):
        for j in range(i + 1, n):
            mat[i][j], mat[j][i] = mat[j][i], mat[i][j]  # transpose
    for row in mat:
        row.reverse()  # reverse each row
    return mat

grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
assert rotate_90_clockwise(grid) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
print("15. in-place rotate 90 ->", grid)


# ---- 16. 2D grid boundary-check helper for simulation problems ----
# A tiny `in_bounds` helper (and a DIRECTIONS list) removes repeated
# `0 <= r < rows and 0 <= c < cols` checks scattered through simulation
# or grid-walk code, which is where off-by-one bugs love to hide.
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right

def in_bounds(r, c, rows, cols):
    return 0 <= r < rows and 0 <= c < cols

def neighbors(r, c, rows, cols):
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc, rows, cols):
            yield nr, nc

grid_rows, grid_cols = 3, 3
corner_neighbors = sorted(neighbors(0, 0, grid_rows, grid_cols))
assert corner_neighbors == [(0, 1), (1, 0)]
print("16. grid boundary helper ->", corner_neighbors)


print("\nAll super-tricks checks passed.")

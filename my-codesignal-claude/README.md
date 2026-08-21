# my-codesignal-claude

Original CodeSignal-GCA-style practice material: a Python idiom cheat sheet
plus 50 hand-authored easy/medium problems across the assessment's core
focus areas (arrays, hash maps, log parsing, matrix manipulation, basic
simulation). Everything here is original content — classic, well-known
algorithmic ideas written in fresh wording, not copied from any platform.

Written for an established (not bleeding-edge) Python 3 runtime: no
`match`/`case`, no `X | Y` type unions, no walrus-heavy code.

**Start here:** [`claude-super-tricks.py`](claude-super-tricks.py) — a
runnable, section-by-section cheat sheet of fast-implementation idioms
(`defaultdict`, `Counter`, `deque`, `heapq`, `itertools`, string building,
`sorted(key=...)`, `enumerate`, fast stdin parsing, set algebra,
comprehensions, matrix transpose/rotation, grid boundary helpers, and light
log-parsing regex). Run it directly: `python3 claude-super-tricks.py`.

Every problem file follows the same shape: a docstring problem statement,
an empty `solve()` stub to fill in yourself, and a `_reference()` solution
with self-checking asserts you can run directly (`python3 <file>.py`).

## Arrays (`problems/arrays/`)

| # | Title | Difficulty | File |
|---|-------|------------|------|
| 1 | Running Max Delta | Easy | `easy_01_running_max_delta.py` |
| 2 | Zero Shift | Easy | `easy_02_zero_shift.py` |
| 3 | Second Largest Distinct Value | Easy | `easy_03_second_largest_distinct.py` |
| 4 | Rotate Array Left | Easy | `easy_04_rotate_left.py` |
| 5 | Bounds Clamp Count | Easy | `easy_05_bounds_clamp_count.py` |
| 6 | Max Subarray Sum With One Optional Removal | Medium | `medium_01_max_subarray_one_removal.py` |
| 7 | Product Except Self | Medium | `medium_02_product_except_self.py` |
| 8 | Max Area Between Two Lines | Medium | `medium_03_max_area_between_lines.py` |
| 9 | Minimum Length Subarray At Least Target | Medium | `medium_04_min_length_subarray_sum.py` |
| 10 | Trapped Rainwater | Medium | `medium_05_trapped_rainwater.py` |

## Hash Maps (`problems/hashmaps/`)

| # | Title | Difficulty | File |
|---|-------|------------|------|
| 11 | Pair Sum Lookup | Easy | `easy_01_pair_sum_lookup.py` |
| 12 | First Unique Character | Easy | `easy_02_first_unique_char.py` |
| 13 | Anagram Check | Easy | `easy_03_anagram_check.py` |
| 14 | Majority Element | Easy | `easy_04_majority_element.py` |
| 15 | Top Frequent Word | Easy | `easy_05_word_frequency_top.py` |
| 16 | Group Anagrams | Medium | `medium_01_group_anagrams.py` |
| 17 | Longest Consecutive Run | Medium | `medium_02_longest_consecutive_run.py` |
| 18 | Count Subarrays With Sum K | Medium | `medium_03_subarray_sum_equals_k.py` |
| 19 | Longest Substring Without Repeats | Medium | `medium_04_longest_substring_no_repeat.py` |
| 20 | All Unique Pair Sums | Medium | `medium_05_two_sum_all_pairs_unique.py` |

## Log Parsing (`problems/log_parsing/`)

| # | Title | Difficulty | File |
|---|-------|------------|------|
| 21 | Extract Log Levels | Easy | `easy_01_extract_log_levels.py` |
| 22 | Count Error Lines | Easy | `easy_02_count_errors.py` |
| 23 | Extract User IDs | Easy | `easy_03_extract_user_ids.py` |
| 24 | Filter Malformed Lines | Easy | `easy_04_filter_malformed_lines.py` |
| 25 | Last Error Message | Easy | `easy_05_last_error_message.py` |
| 26 | Group Counts By Level | Medium | `medium_01_group_counts_by_level.py` |
| 27 | Error Burst Detection | Medium | `medium_02_sliding_window_error_burst.py` |
| 28 | Session Duration Per User | Medium | `medium_03_session_duration.py` |
| 29 | Top N Error Sources | Medium | `medium_04_top_n_error_sources.py` |
| 30 | Parse And Sum Durations | Medium | `medium_05_parse_and_repair_durations.py` |

## Matrix (`problems/matrix/`)

| # | Title | Difficulty | File |
|---|-------|------------|------|
| 31 | Matrix Transpose | Easy | `easy_01_matrix_transpose.py` |
| 32 | Row And Column Sums | Easy | `easy_02_row_sums.py` |
| 33 | Diagonal Sum | Easy | `easy_03_diagonal_sum.py` |
| 34 | Flatten In Row-Major Order | Easy | `easy_04_flatten_matrix.py` |
| 35 | Count Positive Cells Per Row | Easy | `easy_05_count_positive_cells.py` |
| 36 | Rotate Matrix In Place | Medium | `medium_01_rotate_in_place.py` |
| 37 | Spiral Order Traversal | Medium | `medium_02_spiral_order.py` |
| 38 | Largest Connected Region | Medium | `medium_03_flood_fill_region_size.py` |
| 39 | Zero Out Rows And Columns | Medium | `medium_04_set_zeroes.py` |
| 40 | Search A Row/Column Sorted Matrix | Medium | `medium_05_search_sorted_matrix.py` |

## Simulation (`problems/simulation/`)

| # | Title | Difficulty | File |
|---|-------|------------|------|
| 41 | Robot Walk Final Position | Easy | `easy_01_robot_walk.py` |
| 42 | Run-Length Encode | Easy | `easy_02_run_length_encode.py` |
| 43 | Elevator Final Floor | Easy | `easy_03_elevator_final_floor.py` |
| 44 | Apply Undo Stack | Easy | `easy_04_undo_stack_editor.py` |
| 45 | Traffic Light State After N Seconds | Easy | `easy_05_traffic_light_cycle.py` |
| 46 | Grid Robot With Obstacles | Medium | `medium_01_grid_robot_obstacles.py` |
| 47 | Bank Queue Wait Times | Medium | `medium_02_bank_queue_simulation.py` |
| 48 | Conveyor Belt Bin Packing | Medium | `medium_03_conveyor_belt_packing.py` |
| 49 | One Step Of Life | Medium | `medium_04_game_of_life_step.py` |
| 50 | Vending Machine Change | Medium | `medium_05_vending_machine.py` |

All 50 files verified to run cleanly (`python3 <file>.py` exits 0 with
"All reference checks passed.") as of this commit.

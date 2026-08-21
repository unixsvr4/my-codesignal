"""
Problem: Parse And Sum Durations
Category: Log Parsing | Difficulty: Medium

Given a list of log lines where each line ends with a duration token
like "dur=250ms" or "dur=2s" (milliseconds or whole seconds), parse
every duration into milliseconds and return the total across all
lines. Lines with no "dur=" token contribute 0 and should be skipped
without crashing the parser.

Example:
Input: ["a dur=250ms", "b dur=2s", "c no duration here"]
Output: 2250
"""


def solve(lines):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(lines):
    total_ms = 0
    for line in lines:
        for field in line.split():
            if field.startswith("dur="):
                token = field[len("dur="):]
                if token.endswith("ms"):
                    total_ms += int(token[:-2])
                elif token.endswith("s"):
                    total_ms += int(token[:-1]) * 1000
                break
    return total_ms


if __name__ == "__main__":
    assert _reference(["a dur=250ms", "b dur=2s", "c no duration here"]) == 2250
    assert _reference([]) == 0
    assert _reference(["x dur=1000ms"]) == 1000
    print("All reference checks passed.")

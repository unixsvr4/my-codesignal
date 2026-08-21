"""
Problem: Apply Undo Stack
Category: Simulation | Difficulty: Easy

Simulate a simple text editor buffer. You are given a list of
operations, where each operation is one of:
  - a string starting with "type:" followed by text to append to the
    buffer (e.g. "type:hello")
  - the exact string "undo", which removes the most recent "type"
    operation's effect (restores the buffer to what it was right
    before that type happened). "undo" on an empty history does
    nothing.
Return the final buffer string after applying every operation in order.

Example:
Input: ["type:ab", "type:cd", "undo", "type:ef"]
Output: "abef"
"""


def solve(operations):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(operations):
    history = [""]  # history[-1] is the current buffer state
    for op in operations:
        if op == "undo":
            if len(history) > 1:
                history.pop()
        else:
            text = op[len("type:"):]
            history.append(history[-1] + text)
    return history[-1]


if __name__ == "__main__":
    assert _reference(["type:ab", "type:cd", "undo", "type:ef"]) == "abef"
    assert _reference(["undo"]) == ""
    assert _reference(["type:x", "undo", "undo"]) == ""
    print("All reference checks passed.")

"""
Problem: Run-Length Encode
Category: Simulation | Difficulty: Easy

Given a string, compress it using run-length encoding: each maximal run
of the same character becomes that character followed by the run's
length (even if the length is 1). Return the encoded string.

Example:
Input: "aaabbc"
Output: "a3b2c1"
"""


def solve(text):
    """Implement this."""
    pass


# --- Reference solution ---
def _reference(text):
    if not text:
        return ""

    parts = []
    current_char = text[0]
    count = 1

    for ch in text[1:]:
        if ch == current_char:
            count += 1
        else:
            parts.append(current_char + str(count))
            current_char = ch
            count = 1
    parts.append(current_char + str(count))

    return "".join(parts)


if __name__ == "__main__":
    assert _reference("aaabbc") == "a3b2c1"
    assert _reference("") == ""
    assert _reference("abc") == "a1b1c1"
    print("All reference checks passed.")

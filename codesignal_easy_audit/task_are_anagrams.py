"""
Solution for: are_anagrams
"""

```python
def areAnagrams(s1: str, s2: str) -> bool:
    """
    Determines if two strings are anagrams of each other.

    Two strings are anagrams if they contain the same characters with the same
    frequencies, regardless of order. This implementation uses a frequency
    array for optimal performance given the constraint of lowercase English letters.

    Args:
        s1: The first string, consisting of lowercase English letters.
        s2: The second string, consisting of lowercase English letters.

    Returns:
        True if s1 and s2 are anagrams, False otherwise.

    Time Complexity: O(N + M), where N is the length of s1 and M is the length of s2.
                     This is because we iterate through each string once.
                     In the worst case, this is O(L) where L is the length of the longer string.
    Space Complexity: O(1) because the size of the frequency array is fixed at 26
                      (for lowercase English letters), regardless of the input string lengths.
    """
    # Anagrams must have the same length. This is an O(1) early exit.
    if len(s1) != len(s2):
        return False

    # Use an array of size 26 to store character frequencies for lowercase English letters.
    # Index 0 corresponds to 'a', 1 to 'b', ..., 25 to 'z'.
    char_counts = [0] * 26

    # Iterate through the first string and increment counts for each character.
    for char in s1:
        # Convert character to an integer index (0-25)
        char_counts[ord(char) - ord('a')] += 1

    # Iterate through the second string and decrement counts.
    for char in s2:
        # Convert character to an integer index
        index = ord(char) - ord('a')
        char_counts[index] -= 1

        # If a count becomes negative, it means s2 has more of this character
        # than s1, so they cannot be anagrams. We can return False immediately.
        if char_counts[index] < 0:
            return False

    # If we reach this point, it means:
    # 1. The strings have the same length.
    # 2. No character in s2 appeared more times than it appeared in s1.
    # Given these two conditions, all counts in `char_counts` must necessarily be zero.
    # (If any count were positive, it would imply s1 had more of that character,
    # which, with equal lengths, would mean s2 had more of some *other* character,
    # leading to a negative count and an early return.)
    return True

```
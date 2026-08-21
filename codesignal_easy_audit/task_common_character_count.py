"""
Solution for: commonCharacterCount
Task ID: common_character_count
"""

To determine the number of common characters between two strings, we need to count the occurrences of each character in both strings and then sum the minimum counts for each character. For example, if 'a' appears 2 times in `s1` and 3 times in `s2`, they have 2 'a's in common.

This problem is ideally suited for using frequency maps (or hash maps/dictionaries). Python's `collections.Counter` is a specialized dictionary subclass that makes this task very straightforward and efficient.

### Solution

```python
import collections

def commonCharacterCount(s1: str, s2: str) -> int:
    """
    Calculates the number of common characters between two strings.

    Two characters are considered common if they both appear in both strings.
    The count for each character is based on the minimum occurrences of that
    character in either string.

    Args:
        s1: The first string, consisting of lowercase English letters.
            Constraints: 1 <= s1.length <= 1000.
        s2: The second string, consisting of lowercase English letters.
            Constraints: 1 <= s2.length <= 1000.

    Returns:
        The total number of common characters.

    Example:
        For s1 = "aabcc" and s2 = "adcaa", the output is 3.
        Explanation:
        - 'a': min(count('a' in s1), count('a' in s2)) = min(2, 3) = 2
        - 'b': min(count('b' in s1), count('b' in s2)) = min(1, 0) = 0
        - 'c': min(count('c' in s1), count('c' in s2)) = min(2, 1) = 1
        Total: 2 + 0 + 1 = 3
    """
    # Create frequency maps for both strings using collections.Counter.
    # Counter is a dict subclass that simplifies counting hashable objects.
    # It's part of Python's standard library and is highly optimized.
    counts1 = collections.Counter(s1)
    counts2 = collections.Counter(s2)

    common_chars_count = 0

    # Iterate through the unique characters found in the first string's counter.
    # We only need to check characters that exist in at least one string.
    # Counter.keys() provides these unique characters efficiently.
    for char in counts1.keys():
        # The number of common occurrences for a specific character is the minimum
        # of its count in s1 and its count in s2.
        # Counter objects gracefully return 0 for keys that are not present,
        # which simplifies this calculation as we don't need explicit .get(char, 0).
        common_chars_count += min(counts1[char], counts2[char])

    return common_chars_count

```

### Complexity Analysis

*   **Time Complexity: O(N1 + N2)**
    *   Creating `counts1 = collections.Counter(s1)` takes O(N1) time, where N1 is the length of `s1`.
    *   Creating `counts2 = collections.Counter(s2)` takes O(N2) time, where N2 is the length of `s2`.
    *   The loop iterates over the unique characters present in `s1`. Since the input strings consist of lowercase English letters, there are at most 26 unique characters. This loop therefore runs at most O(ALPHABET_SIZE) times, which is a constant (26). Inside the loop, dictionary lookups (e.g., `counts1[char]`, `counts2[char]`) and the `min` operation take O(1) time on average.
    *   The dominant operations are creating the `Counter` objects, leading to a total time complexity of O(N1 + N2).

*   **Space Complexity: O(ALPHABET_SIZE)**
    *   Both `counts1` and `counts2` store character frequencies. Since there are only 26 possible lowercase English letters, each `Counter` will store at most 26 key-value pairs. This is a constant amount of space relative to the input string lengths, hence it's considered O(1) or more precisely O(ALPHABET_SIZE).
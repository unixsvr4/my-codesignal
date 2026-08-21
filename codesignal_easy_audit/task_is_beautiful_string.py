"""
Solution for: is_beautiful_string
"""

The task requires us to determine if a given string is "beautiful". According to the *corrected* definition provided in the problem description, a string is beautiful if the occurrence count of each lowercase English letter is greater than or equal to the occurrence count of the next letter in the alphabet. This means:
`count('a') >= count('b')`
`count('b') >= count('c')`
...
`count('y') >= count('z')`

Letters that do not appear in the string are considered to have a count of 0.

To solve this, we can follow these steps:

1.  **Count Character Occurrences:** We'll create an array (or list in Python) of size 26, initialized with zeros. Each index in this array will correspond to a lowercase English letter (e.g., index 0 for 'a', index 1 for 'b', ..., index 25 for 'z'). We then iterate through the `inputString`, and for each character, we increment the count at its corresponding index in our array.

2.  **Verify Beauty Condition:** After counting all characters, we iterate through our counts array from index 0 to 24 (representing 'a' through 'y'). For each index `i`, we compare `char_counts[i]` (the count of the current letter) with `char_counts[i+1]` (the count of the next letter in the alphabet). If at any point `char_counts[i]` is less than `char_counts[i+1]`, the string does not meet the beautiful string criteria, and we can immediately return `False`.

3.  **Return Result:** If the loop completes without finding any violations, it means all conditions are satisfied, and the string is beautiful. In this case, we return `True`.

This approach ensures that we handle all 26 lowercase English letters, including those not present in the `inputString` (which will have a count of 0), and efficiently check the required monotonic non-increasing property of character counts.

```python
def isBeautifulString(inputString: str) -> bool:
    """
    Checks if a string is "beautiful" based on the occurrence counts of its letters.

    A string is beautiful if the occurrence count of each lowercase English letter
    in it is greater than or equal to the occurrence count of the next letter
    in the alphabet. Specifically:
    count('a') >= count('b')
    count('b') >= count('c')
    ...
    count('y') >= count('z')

    Letters not present in the string are considered to have a count of 0.

    Args:
        inputString: A string consisting of lowercase English letters.
                     Constraints: 1 <= inputString.length <= 10^5.

    Returns:
        True if the string is beautiful, False otherwise.

    Time Complexity: O(N), where N is the length of inputString.
                     The algorithm iterates through the input string once to
                     tally character counts, which takes O(N) time.
                     Subsequently, it iterates through a fixed-size array of 26
                     elements to check the beauty condition, which is O(1) time.
                     The dominant factor is O(N).

    Space Complexity: O(1).
                      A fixed-size list (26 integers) is used to store character
                      counts, regardless of the input string's length. This
                      consumes constant space.
    """
    # Initialize an array of 26 zeros to store counts for 'a' through 'z'.
    # char_counts[0] will store the count of 'a', char_counts[1] for 'b', etc.
    char_counts = [0] * 26

    # Populate the counts array by iterating through the input string.
    # We use ord(char) - ord('a') to get the 0-indexed position for each character.
    for char_code in map(ord, inputString):
        index = char_code - ord('a')
        char_counts[index] += 1

    # Check the beauty condition: count(current_char) >= count(next_char).
    # We iterate from 'a' (index 0) up to 'y' (index 24).
    # The comparison char_counts[i] >= char_counts[i+1] covers all pairs,
    # including 'y' vs 'z' when i=24.
    for i in range(25):  # Loop from i=0 to i=24
        if char_counts[i] < char_counts[i+1]:
            return False  # Condition violated, string is not beautiful

    # If the loop completes, all conditions were met.
    return True

```
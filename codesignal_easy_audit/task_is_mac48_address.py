"""
Solution for: is_mac48_address
"""

```python
def isMAC48Address(inputString: str) -> bool:
    """
    Checks if the given string is a valid MAC-48 address.

    A valid MAC-48 address consists of six groups of two hexadecimal digits (0-9, A-F),
    separated by hyphens. The total length must be exactly 17 characters.

    Args:
        inputString: A string representing a potential MAC-48 address.

    Returns:
        True if inputString is a valid MAC-48 address, False otherwise.

    Time Complexity: O(1)
        The input string length is strictly constrained (1 <= length <= 20),
        and a valid MAC-48 address has a fixed length of 17 characters.
        All operations (length check, string split, fixed number of group and character checks)
        are performed on a constant-sized input, making the overall time complexity constant.

    Space Complexity: O(1)
        The space used for storing the split groups and other temporary variables
        is constant, as the number of groups (6) and their maximum length (2) are fixed.
    """
    # Step 1: Initial Length Check
    # A valid MAC-48 address has 6 groups * 2 digits + 5 hyphens = 12 + 5 = 17 characters.
    if len(inputString) != 17:
        return False

    # Step 2: Split by Hyphens
    # This should result in exactly 6 parts.
    groups = inputString.split('-')

    # Check if splitting resulted in the correct number of groups.
    if len(groups) != 6:
        return False

    # Step 3: Validate Each Group
    for group in groups:
        # Each group must have exactly two characters.
        if len(group) != 2:
            return False

        # Each character in the group must be a valid hexadecimal digit.
        for char in group:
            # A hexadecimal digit is '0'-'9' or 'A'-'F'.
            # The problem description implies uppercase A-F, so we check for that range.
            if not (('0' <= char <= '9') or ('A' <= char <= 'F')):
                return False

    # If all checks pass, the string is a valid MAC-48 address.
    return True

```
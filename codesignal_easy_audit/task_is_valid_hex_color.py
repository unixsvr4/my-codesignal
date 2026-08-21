"""
Solution for: is_valid_hex_color
"""

```python
def isValidHexColor(colorCode: str) -> bool:
    """
    Determines if a given string represents a valid 6-digit hexadecimal color code.

    A valid hex color code must:
    1. Start with a '#' symbol.
    2. Be exactly 7 characters long (1 for '#' + 6 for hex digits).
    3. Have 6 hexadecimal digits (0-9, A-F, case-insensitive) following the '#'.

    Args:
        colorCode (str): A string representing a potential hex color code.

    Returns:
        bool: True if colorCode is a valid 6-digit hex color, False otherwise.

    Time Complexity: O(1)
        The length of the input string `colorCode` is constrained to a maximum of 10.
        The length check is O(1). The first character check is O(1).
        The loop iterates a maximum of 6 times (a constant number) to check the hex digits.
        Each character lookup in `valid_hex_digits` (a constant-size string) is effectively O(1).
        Thus, the overall time complexity is constant.

    Space Complexity: O(1)
        A few variables are used to store the input string, a constant string for valid
        hexadecimal digits, and a loop variable. No data structures grow with the
        input size. Thus, the overall space complexity is constant.
    """
    # 1. Check the total length of the string.
    # A valid 6-digit hex color code (e.g., "#RRGGBB") must be exactly 7 characters long.
    if len(colorCode) != 7:
        return False

    # 2. Check if the string starts with '#'.
    if colorCode[0] != '#':
        return False

    # 3. Check if the remaining 6 characters are valid hexadecimal digits.
    # Valid hex digits are 0-9 and A-F (case-insensitive).
    valid_hex_digits = "0123456789abcdefABCDEF"

    # Iterate through the characters from the second position (index 1) to the end.
    for char in colorCode[1:]:
        if char not in valid_hex_digits:
            return False  # Found an invalid hex digit

    # If all checks pass, the color code is valid.
    return True

```
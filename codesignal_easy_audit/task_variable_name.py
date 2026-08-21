"""
Solution for: variable_name
"""

```python
def variableName(name: str) -> bool:
    """
    Checks if the given string is a correct variable name according to specific rules.

    A correct variable name must:
    1. Consist only of English letters (a-z, A-Z), digits (0-9), and underscores (_).
    2. Not start with a digit.

    Args:
        name (str): The string to check.
                    Constraints: 1 <= name.length <= 10.

    Returns:
        bool: True if 'name' is a correct variable name, False otherwise.

    Time Complexity: O(n), where n is the length of the input string 'name'.
                     The function iterates through the string at most once.
    Space Complexity: O(1), as only a constant amount of extra space is used
                      regardless of the input string's length.
    """
    # Rule 2: A variable name cannot start with a digit.
    # The problem constraints guarantee name.length >= 1, so name[0] is always safe.
    if name[0].isdigit():
        return False

    # Rule 1: A variable name must consist only of English letters, digits, and underscores.
    for char in name:
        # Check if the character is an English letter, a digit, or an underscore.
        # If it's none of these, the name is invalid.
        if not (char.isalpha() or char.isdigit() or char == '_'):
            return False

    # If all characters pass the checks and the first character is not a digit,
    # then the string is a correct variable name.
    return True

```
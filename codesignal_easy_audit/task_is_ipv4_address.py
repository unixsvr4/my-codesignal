"""
Solution for: is_ipv4_address
"""

```python
def isIPv4Address(inputString: str) -> bool:
    """
    Checks if the given string is a valid IPv4 address.

    An IPv4 address is a string of four decimal numbers (octets) separated by dots.
    Each octet must adhere to the following rules:
    1. It must not be an empty string.
    2. It must consist only of digits (0-9).
    3. It must not have leading zeros, unless the octet itself is "0".
       (e.g., "01" is invalid, but "0" is valid).
    4. When converted to an integer, its value must be between 0 and 255 inclusive.

    Args:
        inputString: A string representing a potential IPv4 address.
                     Constraints: 1 <= inputString.length <= 30.

    Returns:
        True if inputString is a valid IPv4 address, False otherwise.

    Time Complexity: O(L), where L is the length of inputString.
                     The `split()` operation iterates through the string once.
                     The subsequent loop runs a fixed number of times (4 iterations),
                     and operations within the loop (e.g., `isdigit()`, `int()`)
                     operate on very short strings (max 3 characters), making them
                     effectively constant time.
                     Given L <= 30, this is practically constant time.

    Space Complexity: O(L), where L is the length of inputString.
                      The `split()` operation creates a list of strings. In the worst case,
                      the total length of these strings is proportional to L.
                      Given L <= 30, this is practically constant space.
    """
    parts = inputString.split('.')

    # An IPv4 address must consist of exactly four parts (octets).
    if len(parts) != 4:
        return False

    for part in parts:
        # Rule 1: Each part must not be empty.
        if not part:
            return False

        # Rule 2: Each part must consist only of digits.
        if not part.isdigit():
            return False

        # Rule 3: Check for leading zeros.
        # A part like "01", "007" is invalid. "0" itself is valid.
        # This condition checks if the part has more than one digit AND starts with '0'.
        if len(part) > 1 and part[0] == '0':
            return False

        # Rule 4: Convert the part to an integer and check if it's within the valid range [0, 255].
        num = int(part)
        if not (0 <= num <= 255):
            return False

    # If all four parts pass all validation rules, the string is a valid IPv4 address.
    return True
```
"""
Solution for: find_email_domain
"""

```python
def findEmailDomain(address: str) -> str:
    """
    Finds the domain part of a given email address.

    The domain part is everything after the '@' symbol.
    It is guaranteed that the address contains exactly one '@' symbol,
    and it is not the first or last character.

    Args:
        address: A string representing a valid email address.
                 Constraints: 5 <= address.length <= 50.

    Returns:
        The domain part of the email address as a string.

    Time Complexity: O(N), where N is the length of the address string.
                     This is because `str.find()` iterates through the string
                     to locate the '@' symbol, and string slicing creates a
                     new string proportional to the length of the domain.

    Space Complexity: O(N), where N is the length of the address string.
                      This is due to creating a new string to store the
                      extracted domain part. In the worst case, the domain
                      can be almost the entire length of the original address.
    """
    # Find the index of the '@' symbol.
    # The problem guarantees exactly one '@' symbol and that it's not
    # the first or last character, so `find` will always return a valid index.
    at_index = address.find('@')

    # The domain part starts immediately after the '@' symbol.
    # We use string slicing to extract the substring from `at_index + 1`
    # to the end of the string.
    domain_part = address[at_index + 1:]

    return domain_part

```
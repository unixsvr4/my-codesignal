"""
Solution for: roman_to_integer
"""

```python
class Solution:
    def romanToInt(self, s: str) -> int:
        """
        Converts a Roman numeral string to its integer equivalent.

        This function processes the Roman numeral string from right to left.
        It leverages the rule that if a Roman numeral symbol has a smaller value
        than the symbol immediately to its right, it indicates a subtraction
        (e.g., IV = 4, IX = 9). Otherwise, the symbol's value is added.

        Args:
            s: A string representing a Roman numeral.
               Constraints:
               - 1 <= s.length <= 15
               - s contains only the characters ('I', 'V', 'X', 'L', 'C', 'D', 'M').
               - It is guaranteed that s is a valid Roman numeral in the range [1, 3999].

        Returns:
            An integer representing the decimal value of the Roman numeral.

        Time Complexity: O(N), where N is the length of the input string `s`.
                         The algorithm iterates through the string exactly once.
        Space Complexity: O(1), as it uses a fixed-size dictionary for Roman numeral
                          symbol values and a few constant-size variables, regardless
                          of the input string's length.
        """
        roman_map = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0
        # Initialize prev_value to 0. This will hold the integer value of the
        # Roman numeral character processed in the previous iteration (to the right).
        prev_value = 0 

        # Iterate through the string from the last character to the first.
        # `reversed(s)` provides an iterator that yields characters in reverse order.
        for char in reversed(s):
            current_value = roman_map[char]

            # If the current symbol's value is less than the value of the symbol
            # immediately to its right (prev_value), it means we have a subtractive case.
            # For example, in "IV", when processing 'I', prev_value will be 5 (from 'V').
            # Since 1 < 5, we subtract 1 from the total.
            if current_value < prev_value:
                total -= current_value
            else:
                # Otherwise, it's an additive case (e.g., "VI", "III").
                total += current_value
            
            # Update prev_value for the next iteration (moving further left).
            prev_value = current_value
            
        return total

```
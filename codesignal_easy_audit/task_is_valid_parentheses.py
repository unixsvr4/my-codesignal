"""
Solution for: is_valid_parentheses
"""

```python
class Solution:
    def isValidParentheses(self, s: str) -> bool:
        """
        Determines if the input string of parentheses is valid.

        An input string is valid if:
        1. Open brackets must be closed by the same type of brackets.
        2. Open brackets must be closed in the correct order.
        3. Every close bracket has a corresponding open bracket of the same type.

        Args:
            s: A string consisting of parentheses only.
               Constraints: 1 <= s.length <= 10^3.

        Returns:
            True if the input string is valid, false otherwise.

        Time Complexity: O(N), where N is the length of the input string s.
                         Each character in the string is processed exactly once.
                         Stack operations (push, pop) and dictionary lookups take
                         O(1) time on average.

        Space Complexity: O(N), where N is the length of the input string s.
                          In the worst-case scenario (e.g., a string like "((((("),
                          the stack could store up to N/2 opening brackets.
        """
        stack = []
        # A dictionary to map closing brackets to their corresponding opening brackets.
        # This allows for quick lookup and validation of bracket types.
        bracket_map = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        # Iterate through each character in the input string
        for char in s:
            if char in bracket_map:  # Current character is a closing bracket
                # Check two conditions for invalidity:
                # 1. The stack is empty: This means a closing bracket appeared without
                #    any corresponding open bracket to match it.
                # 2. The top of the stack does not match the expected opening bracket:
                #    Pop the top element from the stack and compare it with the
                #    required opening bracket for the current closing bracket.
                if not stack or stack.pop() != bracket_map[char]:
                    return False
            else:  # Current character is an opening bracket
                # Push the opening bracket onto the stack. It waits for its
                # corresponding closing bracket.
                stack.append(char)

        # After iterating through all characters:
        # If the stack is empty, it means all opening brackets have been correctly
        # matched and closed. The string is valid.
        # If the stack is not empty, it means there are unclosed opening brackets.
        # The string is invalid.
        return not stack

```
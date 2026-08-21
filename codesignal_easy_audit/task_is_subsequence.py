"""
Solution for: is_subsequence
"""

```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        Checks if string s is a subsequence of string t.

        A subsequence is formed from the original string by deleting some (or none)
        of the characters without disturbing the relative positions of the remaining characters.

        Args:
            s: The potential subsequence string, consisting only of lowercase English letters.
               Constraints: 0 <= s.length <= 100.
            t: The main string to check against, consisting only of lowercase English letters.
               Constraints: 0 <= t.length <= 10^4.

        Returns:
            True if s is a subsequence of t, False otherwise.

        Time Complexity: O(len(t))
            The algorithm uses a two-pointer approach. In the worst case, the pointer
            for string `t` (`t_ptr`) traverses the entire length of `t`. The pointer
            for string `s` (`s_ptr`) advances only when a match is found. Since `t_ptr`
            advances in every iteration, the loop runs at most `len(t)` times.
            Each operation inside the loop (character comparison, pointer increment)
            takes constant time. Therefore, the overall time complexity is linear
            with respect to the length of `t`.

        Space Complexity: O(1)
            The algorithm uses a constant amount of extra space for storing the two
            pointers (`s_ptr`, `t_ptr`) and the lengths of the strings. No additional
            data structures are created that scale with the input size.
        """
        s_ptr = 0  # Pointer for string s
        t_ptr = 0  # Pointer for string t
        
        len_s = len(s)
        len_t = len(t)

        # Iterate through both strings using two pointers
        # The loop continues as long as there are characters left to check in both s and t.
        while s_ptr < len_s and t_ptr < len_t:
            # If the character at s_ptr matches the character at t_ptr,
            # it means we've found the current character of s in t in the correct order.
            # So, we advance the pointer for s to look for the next character.
            if s[s_ptr] == t[t_ptr]:
                s_ptr += 1
            
            # Regardless of a match, we always advance the pointer for t.
            # This is because we need to continue searching through t for the
            # current (or next) character of s.
            t_ptr += 1
        
        # After the loop finishes, if s_ptr has successfully reached the end of string s
        # (i.e., s_ptr is equal to len_s), it means all characters of s were found
        # in t in their correct relative order. Thus, s is a subsequence of t.
        # Otherwise, if s_ptr did not reach len_s, it means some characters of s
        # were not found or not in the correct order, so s is not a subsequence.
        return s_ptr == len_s

```
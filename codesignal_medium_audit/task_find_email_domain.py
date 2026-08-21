"""
Solution for: find_email_domain
"""

Here is the audit review and optimized Python 3 solution for the **Find Email Domain** task.

---

### Audit Feedback
* **Baseline Issue:** The provided baseline (`address.split('@')[-1]`) scans and splits the entire string on every `@` symbol, allocating a full list of sub-strings in memory.
* **Optimization:** Using `rpartition('@')` or `rfind('@')` scans from right to left and stops at the last `@` character, reducing memory allocation from $O(N)$ intermediate list storage down to $O(K)$ for the returned slice (where $N$ is string length, and $K$ is domain length).

---

### Optimized Python 3 Solution

```python
def solution(address: str) -> str:
    """Extracts and returns the domain part of an email address (everything after the last '@').

    :param address: str - The input email address string.
    :return: str - The domain portion of the email.

    Time Complexity: O(N) where N is the length of the address string.
                     The search operates from right-to-left and terminates on the first match.
    Space Complexity: O(K) where K is the length of the returned domain substring.
    """
    return address.rpartition("@")[2]
```
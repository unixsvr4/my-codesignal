"""
Solution for: crossword_formation
"""

Here is the optimized, clean Python 3 solution for the **Crossword Formation** task.

### Optimized Python 3 Solution

```python
from itertools import permutations

def solution(words: list[str]) -> int:
    """
    Counts the number of valid crossword formations using 4 given words.

    Time Complexity: O(P * L^4), where P = 4! = 24 (permutations of words)
                     and L is the maximum length of a word (L <= 20).
                     In practice, executes in a few milliseconds (~10^5 ops max).
    Space Complexity: O(L) auxiliary space to store character pair counts for height `h`.
    """
    total_crosswords = 0

    # Try all 24 ordered assignments of the 4 words to:
    # (w1: Top Horizontal, w2: Bottom Horizontal, w3: Left Vertical, w4: Right Vertical)
    for w1, w2, w3, w4 in permutations(words):
        len1, len2 = len(w1), len(w2)
        len3, len4 = len(w3), len(w4)

        # Iterate over all possible rectangle heights h (h >= 2)
        max_h = min(len3, len4)
        for h in range(2, max_h):
            # Precompute frequencies of character pairs at distance h in w3 and w4
            cnt3 = {}
            for j1 in range(len3 - h):
                pair = (w3[j1], w3[j1 + h])
                cnt3[pair] = cnt3.get(pair, 0) + 1

            cnt4 = {}
            for j2 in range(len4 - h):
                pair = (w4[j2], w4[j2 + h])
                cnt4[pair] = cnt4.get(pair, 0) + 1

            if not cnt3 or not cnt4:
                continue

            # Iterate over horizontal intersection starting points (i1, i2) and width w (w >= 2)
            for i1 in range(len1):
                for i2 in range(len2):
                    max_w = min(len1 - i1, len2 - i2)
                    for w in range(2, max_w):
                        # Characters at the 4 intersection corners
                        c1, c2 = w1[i1], w1[i1 + w]
                        c3, c4 = w2[i2], w2[i2 + w]

                        pair_left = (c1, c3)
                        pair_right = (c2, c4)

                        # Check if left and right vertical words support these corner characters at height h
                        if pair_left in cnt3 and pair_right in cnt4:
                            total_crosswords += cnt3[pair_left] * cnt4[pair_right]

    return total_crosswords
```

### Algorithm Explanation

1. **Permutations**: The 4 words are assigned to 4 fixed roles: Top Horizontal ($W_1$), Bottom Horizontal ($W_2$), Left Vertical ($W_3$), and Right Vertical ($W_4$).
2. **Height Optimization ($h \ge 2$)**: For each possible height $h$, we pre-calculate hash maps `cnt3` and `cnt4` storing occurrences of character pairs at index distance $h$ in vertical words $W_3$ and $W_4$.
3. **Width Matching ($w \ge 2$)**: We iterate over starting positions $i_1, i_2$ and width $w$ for top and bottom words. The 4 corner characters are $c_1, c_2$ (from $W_1$) and $c_3, c_4$ (from $W_2$).
4. **Lookup ($O(1)$)**: The total valid configurations for the current geometry are given by multiplying `cnt3[(c1, c3)]` and `cnt4[(c2, c4)]`.
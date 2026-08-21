"""
Solution for: grouping_dishes
"""

Here is the optimized, production-ready Python 3 solution for the **Grouping Dishes** task.

```python
from collections import defaultdict


def solution(dishes: list[list[str]]) -> list[list[str]]:
    """Groups ingredients appearing in at least two dishes with their sorted dish names.

    Args:
        dishes: A list of lists where the first element is the dish name
            and the remaining elements are its ingredients.

    Returns:
        A list of lists, where each inner list begins with an ingredient name
        followed by all dishes containing that ingredient in lexicographical order.
        Only ingredients present in at least 2 dishes are included, sorted lexicographically.

    Time Complexity:
        O(N * M + K log K + K * D log D), where:
        - N is the number of dishes.
        - M is the maximum number of ingredients per dish.
        - K is the number of unique ingredients.
        - D is the maximum number of dishes associated with an ingredient (D <= N).

    Space Complexity:
        O(N * M) auxiliary space to store the ingredient-to-dish mapping
        and construct the final result.
    """
    ingredient_map = defaultdict(list)

    # Map each ingredient to its list of dishes
    for dish_info in dishes:
        dish_name = dish_info[0]
        for ingredient in dish_info[1:]:
            ingredient_map[ingredient].append(dish_name)

    # Filter ingredients appearing in >= 2 dishes and sort lexicographically
    result = []
    for ingredient in sorted(ingredient_map.keys()):
        dish_list = ingredient_map[ingredient]
        if len(dish_list) >= 2:
            result.append([ingredient] + sorted(dish_list))

    return result
```

### Key Highlights & Quality Checks:
1. **Type Hinting**: Added clear type annotations (`list[list[str]]`) for modern Python 3 readability and IDE static analysis.
2. **Efficiency**: Single-pass hash table mapping using `defaultdict` achieves optimal $O(N \cdot M)$ grouping time before sorting.
3. **No Unnecessary Overhead**: Uses native string comparisons via `sorted()`, adhering to ASCII-based lexicographical order required by CodeSignal.
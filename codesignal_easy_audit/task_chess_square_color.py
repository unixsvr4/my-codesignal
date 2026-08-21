"""
Solution for: chess_square_color
"""

```python
def chessBoardSquareColor(coordinate: str) -> bool:
    """
    Determines if a given chessboard square is black or white.

    Assumes 'a1' is a black square. The color pattern follows that
    squares where the sum of (column_index + row_index) is even are black,
    and squares where the sum is odd are white.

    Args:
        coordinate: A string representing the chessboard square (e.g., "a1", "h8").
                    It consists of a lowercase letter ('a' through 'h') followed by
                    a digit ('1' through '8').

    Returns:
        True if the square is black, False if it's white.

    Time Complexity: O(1)
        The operations involve fixed-length string indexing, constant-time
        character-to-integer conversions (`ord`, `int`), and basic arithmetic.
        All these operations complete in constant time regardless of input value,
        as the input string length is always 2.

    Space Complexity: O(1)
        A constant amount of memory is used to store a few variables (col_char,
        row_char, col_index, row_index, sum_of_indices). This memory usage
        does not grow with the input.
    """
    # Extract the column letter (e.g., 'a', 'h') and row digit (e.g., '1', '8')
    col_char = coordinate[0]
    row_char = coordinate[1]

    # Convert the column letter to a 1-based numerical index.
    # 'a' corresponds to 1, 'b' to 2, ..., 'h' to 8.
    # `ord(char) - ord('a')` gives 0 for 'a', 1 for 'b', etc. Add 1 for 1-based indexing.
    col_index = ord(col_char) - ord('a') + 1

    # Convert the row digit character to an integer.
    # '1' corresponds to 1, '2' to 2, ..., '8' to 8.
    row_index = int(row_char)

    # Calculate the sum of the column and row indices.
    sum_of_indices = col_index + row_index

    # Based on the rule that 'a1' (1+1=2, an even sum) is black:
    # If the sum of indices is even, the square is black.
    # If the sum of indices is odd, the square is white.
    # The modulo operator (%) checks for evenness (remainder 0) or oddness (remainder 1).
    return sum_of_indices % 2 == 0

```
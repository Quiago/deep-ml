def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    return [sum([a[row][col] * b [col ] for col in range(len(a[0]))]) for row in range(len(a))] if len(a[0]) == len(b) else -1
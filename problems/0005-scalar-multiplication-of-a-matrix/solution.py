def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    return [[matrix[row][col] * scalar for col in range(len(matrix[0]))] for row in range(len(matrix)) ]
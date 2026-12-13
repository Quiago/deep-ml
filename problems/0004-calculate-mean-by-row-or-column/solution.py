def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    cols = len(matrix[0])
    rows = len(matrix)
    if mode == 'row':
        return [sum(row)/cols for row in matrix]
    else:
        return [sum(matrix[j][i] for j in range(rows)) / rows for i in range(cols)]
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    cols = len(matrix[0])
    rows = len(matrix)
    if mode == 'row':
        return [sum(row)/cols for row in matrix]
    else:
        mean = [0] * cols
        for i in range(cols):
            for j in range(rows):
                mean[i] += matrix[j][i] / rows
        return mean
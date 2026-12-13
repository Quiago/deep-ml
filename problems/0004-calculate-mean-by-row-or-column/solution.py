def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if mode == 'row':
        mean = []
        for row in matrix:
            mean.append(sum(row)/len(matrix[0]))
        return mean
    else:
        mean = [0] * len(matrix[0])
        for i in range(len(matrix[0])):
            for j in range(len(matrix)):
                mean[i] += matrix[j][i] / len(matrix)
        return mean
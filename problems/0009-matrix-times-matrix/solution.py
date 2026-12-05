def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    #return [ sum([a[row][col] * b[col][row] for col in range(len(a[0]))]) for row in range(len(a)) ]
    if len(a[0]) != len(b):
        return -1
    res = [[0 for _ in range(len(b))] for _ in range(len(a))]
    for row in range(len(a)):
        for col in range(len(b[0])):
            total = 0
            for k in range(len(b)):
                total += a[row][k] * b[k][col] 
            res[row][col] = total
    return res
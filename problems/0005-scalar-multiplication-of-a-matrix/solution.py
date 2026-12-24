def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    for row in matrix:
        for j in range(len(row)):
            row[j] *= scalar
    
    return matrix

            


        
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if mode == 'row':
        groups = matrix
    elif mode == 'column':
        groups = zip(*matrix)     
    else:
        raise ValueError("mode must be 'row' or 'column'")

    means = []
    for group in groups:
        means.append(sum(group) / len(group))

    return means
            
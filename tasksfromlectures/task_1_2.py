def f(matrix, diag=True):
    n = len(matrix)
    if diag:
        return [matrix[i][i] for i in range(n)]
    else:
        return [matrix[i][n - 1 - i] for i in range(n)]

print(f([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(f([[1, 2, 3], [4, 5, 6], [7, 8, 9]], diag=False))
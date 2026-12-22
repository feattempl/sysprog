rows = int(input("Количество строк: "))
cols = int(input("Количество столбцов: "))
data = list(map(int, input("Числа через пробел: ").split()))
matrix = [data[i*cols:(i+1)*cols] for i in range(rows)]
for row in matrix:
    print(*row)
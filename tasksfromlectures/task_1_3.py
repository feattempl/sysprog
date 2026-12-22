def shortage(listPapers, k):
    n = 0
    while True:
        need = listPapers[n]
        if k < need:
            return n
        k -= need
        n = (n + 1) % len(listPapers)

print(shortage([5, 1, 5], 22))  # 0
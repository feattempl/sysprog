def search_insert(listNum, targetValue):
    left, right = 0, len(listNum)
    while left < right:
        mid = (left + right) // 2
        if listNum[mid] < targetValue:
            left = mid + 1
        else:
            right = mid
    return left

print(search_insert([1, 3, 5, 6], 5))  # 2
print(search_insert([1, 3, 5, 6], 2))  # 1
print(search_insert([1, 3, 5, 6], 7))  # 4
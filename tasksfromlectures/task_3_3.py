def search_insert(listNum, targetValue):
    left, right = 0, len(listNum)
    while left < right:
        mid = (left + right) // 2
        if listNum[mid] < targetValue:
            left = mid + 1
        else:
            right = mid
    return left

def remove_duplicates(nums):
    if not nums:
        return 0
    k = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            nums[k] = nums[i]
            k += 1
    return k

data_str = """197 130 1
140
201 137
217 164
22
119 13 101 214
208 151
237 156 182
40
174 142 79 110
226 136 170
97
91
135 22 235
96
75
233 175 141
116 148
59
97
231 176 146
83 189 181
215 156
235 174 170
43
83 236
242 154 141 169
215 186
236 178 176
161
242 153 133 149
54
227 185 174
202 234 73 135
201 185
236 156 188
243 156 159 163
112 70 252
12"""

listNum = []
for line in data_str.strip().split("\n"):
    listNum.extend(map(int, line.split()))
listNum_sorted = sorted(listNum)

print("Отсортированный список:", listNum_sorted)
print("Поиск 100:", search_insert(listNum_sorted, 100))
print("Количество уникальных:", remove_duplicates(listNum_sorted.copy()))
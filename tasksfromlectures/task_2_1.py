def reverseWovels(line):
    vowels = "aeiouAEIOU"
    v_list = [c for c in line if c in vowels]
    v_reversed = v_list[::-1]
    result = []
    idx = 0
    for c in line:
        if c in vowels:
            result.append(v_reversed[idx])
            idx += 1
        else:
            result.append(c)
    return "".join(result)

line = input("Введите строку: ")
print(reverseWovels(line))
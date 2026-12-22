def f(n: str) -> str:
    num = int(n)

    def is_palindrome(x: int) -> bool:
        s = str(x)
        return s == s[::-1]

    diff = 1
    while True:
        low = num - diff
        high = num + diff
        low_ok = low >= 0 and is_palindrome(low)
        high_ok = is_palindrome(high)

        if low_ok and high_ok:
            return str(low)          # берём меньшее
        if low_ok:
            return str(low)
        if high_ok:
            return str(high)
        diff += 1

print(f("123"))  # 121
print(f("1"))    # 0
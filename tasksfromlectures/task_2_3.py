def findTarget(targetValue, line):
    return sum(1 for c in line if c in targetValue)

print(findTarget("aA", "aAAbb"))        # 3
print(findTarget("t", "TEXTWORDdoc"))   # 0
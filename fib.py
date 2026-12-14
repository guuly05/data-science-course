target = 108
fibs = [89, 55, 34, 21, 13, 8, 5, 3, 2, 1] 
result = []
for f in fibs:
    if f <= target:
        result.append(f)
        target -= f
print(result)
print(" + ".join(map(str, result)), "=", sum(result))
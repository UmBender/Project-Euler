a = 1
abc = 0
def check(a, b):
    a2, b2 = a * a, b * b
    a_b = a2 + b2
    sq = int(a_b ** (1/2))
    if (sq * sq == a_b):
        return sq
    return -1
while (True):
    for b in range(1, a):
        c= check(a, b)
        if (c == -1):
            continue
        if a + b + c == 1000:
            abc = a * b * c
            break
    if (abc != 0):
        break
    a += 1

print(abc)

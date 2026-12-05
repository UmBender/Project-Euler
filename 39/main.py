
MAXP = 1001
peri = [0] * MAXP

def checkTri(a, b):
    a2, b2 = a * a, b * b
    c2 = a2 + b2
    c = int(c2 ** (1/2))
    #print(f"c({c}), c2({c2})")

    if (c * c) == c2:
        print("FOI")
        return c
    return -1

for i in range(1, 1001):
    for j in range(1, min(1000 - i, i)):
        result = checkTri(i, j)
        if (result == -1):
            continue
        total = i + j + result
        if (total >= MAXP):
            continue
        peri[total] += 1

mPos = 0

for i in range(MAXP):
    #print(f"i({i}): peri({peri[i]})")
    if (peri[mPos] < peri[i]):
        mPos = i

print(peri[mPos])
print(mPos)




from collections import Counter




def check(n) -> int:
    acc = ''
    i = 1
    while (len(acc) < 9):
        acc += str(i * n)
        i += 1
    if (len(acc) != 9):
        return 0

    cnt = Counter(acc)
    for i in range(ord('1'), ord('9') + 1):
        if (cnt[chr(i)] != 1):
            return 0

    return int(acc)



mmax = 0
for i in range(1,1_000_000):
    mmax = max(mmax, check(i))
print(mmax)

        
    



    




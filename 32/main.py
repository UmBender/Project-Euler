total = 0
MAXN = 1_000000
used = set()


def check(a: int, b: int) -> bool:
    p = a * b
    if (p in used):
        return False

    cnt = { i: 1 for i in range(ord('1'), ord('9') + 1)}
    cnt[ord('0')] = 0

    for l in str(a):
        cnt[ord(l)] -= 1 
    for l in str(b):
        cnt[ord(l)] -= 1 
    for l in str(p):
        cnt[ord(l)] -= 1 

    for k in cnt:
        if (cnt[k] != 0): 
            return False
    return True


for i in range(1, MAXN):
    for j in range(1, i + 1):
        p = i * j
        if len(str(p) + str(i) + str(j)) > 9:
            break
        if len(str(p) + str(i) + str(j)) < 9:
            continue
        #print(p)
        if (check(i, j)):
            print(p)
            total += p
            used.add(p)
print(total)
            



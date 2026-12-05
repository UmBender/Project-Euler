info = [i[1:-1] for i in input().split(',')]

sums = [sum(ord(i) - ord('A') + 1 for i in j) for j in info]
print(sums)

triang = set()
for i in range(1, 100):
    actual = (i + 1) * i // 2
    triang.add(actual)

cnt = 0
for i in sums:
    if (i in triang):
        cnt += 1
print(cnt)



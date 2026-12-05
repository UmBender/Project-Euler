MAXN = 1001
direction = "UP"
grid = [[0 for _ in range(0, MAXN)] for _ in range(0, MAXN)]
posi, posj = MAXN // 2, MAXN // 2
grid[posi][posj] = 1
actual = 2


def next():
    global direction, posi, posj, actual
    if (direction == "UP" and grid[posi][posj + 1] == 0):
        direction = "RIGHT"
    elif (direction == "RIGHT" and grid[posi + 1][posj] == 0):
        direction = "DOWN"
    elif (direction == "DOWN" and grid[posi][posj - 1] == 0):
        direction = "LEFT"
    elif (direction == "LEFT" and grid[posi - 1][posj] == 0):
        direction = "UP"

    
    if (direction == "UP"):
        posi -= 1
    if (direction == "RIGHT"):
        posj += 1
    if (direction == "DOWN"):
        posi += 1
    if (direction == "LEFT"):
        posj -= 1

    grid[posi][posj] = actual
    actual += 1


while (actual <= MAXN * MAXN):
    next()
#for i in grid:
#    print(" ".join(str(j) for j in i))
sum = -1
for i in range(0, MAXN):
    sum += grid[i][i]
for i in range(0, MAXN):
    sum += grid[i][MAXN - 1 - i]
print(sum)

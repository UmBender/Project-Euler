actual = 1
while (True):
    okay = True
    for i in range(1, 21):
        if  (actual % i != 0):
            okay = False
            break
    if (okay):
        break
    else:
        actual += 1
print(actual)

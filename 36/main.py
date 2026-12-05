def convertToBin(n) -> str:
    word = ''
    while (n):
        if (n % 2 == 0):
            word += '0'
        else:
            word += '1'
        n //= 2
    return word[::-1]

def checkReverse(word) -> bool:
    temp = word[::-1]
    while (temp[0] == '0'):
        temp = temp[1:]
    print(f"word({word}), temp({temp})")
    return word == temp

total = 0
    
for i in range(1, 1_000_000):
    actual = str(i)
    binActual = convertToBin(i)
    if (checkReverse(actual) and checkReverse(binActual)):
        total += i
print(total)




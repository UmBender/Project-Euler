
from math import gcd
upProd = 1
downProd = 1


def check(fa, fb):
    if (str(fa)[1] != str(fb)[0]):
        return False
    if (fa % 10 == 0 or fb % 10 == 0):
        return False
    if (fa == fb):
        return False

    nva = ord(str(fa)[0]) - ord('0')
    nvb = ord(str(fb)[1]) - ord('0')

    if (((fa * nvb) % (fb * nva) == 0) and ((fa * nvb) // (fb * nva) == 1) ):
        return True
    return False




for i in range(10, 100):
    for j in range(10, 100):
        if (check(i, j)):
            upProd *= i
            downProd *= j

simp = gcd(upProd, downProd)

print(f"{upProd}/{downProd}")
upProd //= simp
downProd //= simp
print(f"{upProd}/{downProd}")

    
    

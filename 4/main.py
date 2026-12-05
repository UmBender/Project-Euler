largest = 0
def checkPalindrome(number: int) -> bool:
    sNumber = str(number)
    sRevNumber = sNumber[::-1]
    return sNumber == sRevNumber

for i in range(100, 1000):
    for j in range(100, 1000):
        actual = i * j
        if (checkPalindrome(actual)):
            largest = max(largest, actual)
print(largest)
    

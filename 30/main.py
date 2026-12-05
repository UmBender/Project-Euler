
s= 0
for i in range(2, 10000000):

    acc = 0
    for j in str(i):
        actual = ord(j) - ord('0')
        #print(f"actual({actual})")
        temp = actual ** 5
        #print(temp)
        acc += temp

    #print(i)

    
    if (acc == i):
        s += i

        print(f"SIM({i}")

    #print("-----------")

print(s)


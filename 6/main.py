lo, hi = 1, 101
ele = [i for i in range(lo, hi)]
sumOfSquare = sum([i * i for i in ele])
squareOfSum = sum(ele) ** 2
print(squareOfSum - sumOfSquare)

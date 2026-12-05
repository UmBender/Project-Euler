total = 0
actual = 1
elements = []
while (total <= 1_000_000):
    total += len(str(actual))
    elements.append(str(actual))
    actual += 1
total = "".join(elements)
actual = 1
prod = 1
while (actual <= 1_000_000):
    prod *= int(total[actual - 1])
    actual *= 10
print(prod)
    

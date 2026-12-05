elements = sorted([i[1:-1] for i in input().split(',')])
acc = 0
for i in range(0, len(elements)):
    mult = i + 1
    actual = sum((ord(i) - ord('A') + 1) for i in elements[i])
    print(f"mult({mult}): elements[mult-1]({elements[i]}), actual({actual}), temp({mult * actual})")
    acc += mult * actual
print(acc)
    


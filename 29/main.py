
uniques = set()
for a in range(2, 101):
    for b in range(2, 101):
        actual = a ** b
        if (not(actual in uniques)):
            uniques.add(actual)

print(len(uniques))

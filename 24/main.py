asdf = [i for i in range(0, 10)]

def next_perm(perm: [int]) -> [int]:
    n = len(perm)
    pivot = -1
    for i in range(n - 2, -1, -1):
        if (perm[i] < perm[i + 1]):
            pivot = i
            break
    if (pivot == -1):
        perm = perm[::-1]
        return perm

    for i in range(n - 1, pivot, -1):
        if (perm[i] > perm[pivot]):
            perm[i], perm[pivot] = perm[pivot], perm[i]
            break

    return perm[0:pivot + 1] + perm[pivot + 1:len(perm)][::-1]





for i in range(1, 1_000_000):
    asdf = next_perm(asdf)
print("".join([str(i) for i in asdf]))


# Project Euler 44
# https://projecteuler.net/problem=44
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, count, permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod

sys.setrecursionlimit(1 << 20)
sys.set_int_max_str_digits(0)

def solve(n: int) -> int:
    pentSet = {((3 * i - 1) * i) // 2 for i in range(1, n)}
    pentList = sorted(list(pentSet))
    mmin = 10 ** 9
    for i in range(len(pentList)):
        for j in range(i + 1):
            if (i < j): assert(False)
            sumNum = pentList[i] + pentList[j]
            diffNum = pentList[i] - pentList[j]
            if (sumNum in pentSet and diffNum in pentSet):
                mmin = min(mmin, diffNum)


    return mmin


def main():
    # check the statement's small case first, e.g. assert solve(10) == 23
    t = time.perf_counter()
    print(solve(10000))
    print(f"{time.perf_counter() - t:.3f}s", file=sys.stderr)


if __name__ == "__main__":
    main()

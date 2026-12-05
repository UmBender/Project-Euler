# Project Euler 45
# https://projecteuler.net/problem=45
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, count, permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod

sys.setrecursionlimit(1 << 20)
sys.set_int_max_str_digits(0)


def solve(n):
    pentSet = {(i * (3 * i - 1)) // 2 for i in range(n)}
    hexSet = {(i * (2 * i - 1)) for i in range(n)}
    for i in range(286, n):
        value = (i * (i + 1)) // 2
        if(value in pentSet and value in hexSet):
            return value
    return 0


def main():
    # check the statement's small case first, e.g. assert solve(10) == 23
    t = time.perf_counter()
    print(solve(1_000_000))
    print(f"{time.perf_counter() - t:.3f}s", file=sys.stderr)


if __name__ == "__main__":
    main()

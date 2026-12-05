# Project Euler 48
# https://projecteuler.net/problem=48
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, count, permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod

sys.setrecursionlimit(1 << 20)
sys.set_int_max_str_digits(0)


def fastExp(base, pot, mod):
    acc = 1
    while (pot):
        if (pot % 2 == 1):
            acc *= base
            acc %= mod
        pot //= 2
        base *= base
        base %= mod 
    return acc



def solve(n):
    sumUp = 0
    mod = 10_000_000_000
    for i in range(1,n + 1):
        actual = fastExp(i, i, mod)
        sumUp += actual
        sumUp %= mod
    return sumUp


def main():
    # check the statement's small case first, e.g. assert solve(10) == 23
    t = time.perf_counter()
    print(solve(1000))
    print(f"{time.perf_counter() - t:.3f}s", file=sys.stderr)


if __name__ == "__main__":
    main()

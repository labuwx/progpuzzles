#!/usr/bin/env python3

import math


def getc(seed, k):
    sl = len(seed)
    ft = lambda n: sl + (n + 1) * n // 2 - 1
    while k >= sl:
        n = math.ceil((-1 + (8 * k - 8 * sl + 9) ** (1 / 2)) / 2)
        assert ft(n - 1) < k <= ft(n)
        k = ft(n) - k + n - 1
    return seed[k]


def getpw(seed, start, length):
    return ''.join(getc(seed, k) for k in range(start, start + length))


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = input.strip().split()
    offset = 100000000000000

    seed = input[1]
    start = int(input[4]) - 1
    length = int(input[7])

    s1 = getpw(seed, start, length)
    s2 = getpw(seed, start + offset, length)

    print(s1)
    print(s2)


main()

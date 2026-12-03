#!/usr/bin/env python3

import itertools as it


def tadd(a, b, t=1):
    return tuple(ai + t * bi for ai, bi in zip(a, b))


def rot90(v):
    return (-v[1], v[0])


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = input.strip().splitlines()

    M = {(x, y) for y, l in enumerate(input) for x, c in enumerate(l) if c == '#'}

    s1 = s2 = 0
    for p1, p2 in it.product(M, repeat=2):
        if not (p1[0] < p2[0] and p1[1] <= p2[1]):
            continue

        v12 = tadd(p2, p1, -1)
        v23 = rot90(v12)
        p3 = tadd(p2, v23)
        v34 = rot90(v23)
        p4 = tadd(p3, v34)

        b = (p3 in M) and (p4 in M)
        s1 += (p1[1] == p2[1]) and b
        s2 += b

    print(s1)
    print(s2)


main()

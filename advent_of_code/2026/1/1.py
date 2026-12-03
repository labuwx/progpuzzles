#!/usr/bin/env python3


from collections import Counter
import math


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = [int(x) for x in input.strip().splitlines()]

    ids = [x for x, _ in Counter(input).most_common()]

    s1 = math.prod(ids[:3])
    s2 = math.prod(ids[-3:])

    print(s1)
    print(s2)


main()

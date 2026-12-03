#!/usr/bin/env python3


from collections import Counter
import itertools as it

waypoints = 'roygbv'


def f(prog):
    s = 0
    wps = it.cycle(waypoints)
    next(wps)

    for x in prog:
        s += 1
        while next(wps) != x:
            s += 1

    return s


def main():
    input = open('input').read().strip()
    # input = open('input_test_1').read().strip()
    # input = open('input_test_2').read().strip()

    s1 = f(input)

    pc = Counter(input)
    s2 = sum((x - 1) * len(waypoints) for x in pc.values())
    wd = {c: -i for i, c in enumerate(waypoints[1:] + waypoints[0])}
    s2 += f(sorted(pc.keys(), key=wd.get))

    print(s1)
    print(s2)


main()

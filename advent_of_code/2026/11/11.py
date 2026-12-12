#!/usr/bin/env python3


import math

LT = 0
GT = 1


def cond2func(cond, condval):
    if cond == LT:
        return lambda val: val < condval
    elif cond == GT:
        return lambda val: val > condval
    else:  # None
        return lambda _: True


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = input.strip().splitlines()

    OPS = []
    for l in input:
        l = l.split()
        if l[2] == 'acc':
            sign = 1
            val = int(l[4])
        else:
            sign = -1
            val = int(l[2])

        cond = condval = None
        if len(l) > 5:
            condval = int(l[8])
            cond = LT if l[7] == '<' else GT

        OPS.append((sign, val, cond, condval))

    s1 = 2026
    intervals = [(-math.inf, math.inf, 1)]  # [,) intervals
    for sign, val, cond, condval in OPS:
        condf = cond2func(cond, condval)
        op = lambda x: sign * x + val
        if condf(s1):
            s1 = op(s1)

        ints_ = []
        for a, b, k in intervals:
            if condf(a) and condf(b - 1):
                ints_.append((op(a), op(b), k))
            elif (not condf(a)) and (not condf(b - 1)):
                ints_.append((a, b, k))
            elif cond == LT:
                ints_.append((op(a), op(condval), k))
                ints_.append((condval, b, k))
            else:  # GT
                ints_.append((a, condval + 1, k))
                ints_.append((op(condval + 1), op(b), k))

        ints_ = [(a if a < b else b + 1, b if a < b else a + 1, k) for a, b, k in ints_]
        endpoints = sorted(
            set([a for a, _, _ in ints_] + [b for _, b, _ in ints_])
            | {-math.inf, math.inf}
        )

        intervals = []
        for a, b in zip(endpoints, endpoints[1:]):
            k = 0
            for aa, bb, kk in ints_:
                if aa <= a and b <= bb:
                    k += kk
            intervals.append((a, b, k))

    s2 = next(k for a, b, k in intervals if a <= 2026 < b)

    print(s1)
    print(s2)


main()

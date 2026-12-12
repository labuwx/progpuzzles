#!/usr/bin/env python3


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

        if len(l) > 5:
            condval = int(l[8])
            if l[7] == '<':
                cond = lambda acc, condval=condval: acc < condval
            else:
                cond = lambda acc, condval=condval: acc > condval
        else:
            cond = lambda _: True

        OPS.append((sign, val, cond))

    acc = 2026
    for sign, val, cond in OPS:
        if cond(acc):
            acc = sign * acc + val
    s1 = acc

    print(s1)
    # print(s2)


main()

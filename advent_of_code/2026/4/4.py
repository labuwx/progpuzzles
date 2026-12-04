#!/usr/bin/env python3


def f(barcode):
    for n in range(1, len(barcode) + 1):
        ins = [None] * n
        for i, x in enumerate(barcode):
            if x == '?':
                continue
            k = i % n
            if ins[k] is not None and ins[k] != x:
                break
            ins[k] = x
        else:
            return n


def main():
    input = open('input').read()
    # input = open('input_test_1').read()
    # input = open('input_test_2').read()
    input = input.strip()

    s1 = sum(f(barcode) for barcode in input.splitlines())
    s2 = f(input.replace('\n', ''))

    print(s1)
    print(s2)


main()

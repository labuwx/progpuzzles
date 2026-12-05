#!/usr/bin/env python3

from collections import deque


def f(x, button):
    if button == 'oct':
        x = int(f'{x:o}')
    elif button == 'bksp':
        x = x // 10
    elif button[0] == '*':
        x *= int(button[1:])
    elif button[0] == '/':
        x //= int(button[1:])
    else:
        a, *b = button.split('->')
        if b:
            x = int(f'{x:d}'.replace(a, b[0]))
        else:
            x = 10 * x + int(a)

    return x


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = [w[1:-1] for w in input.strip().split()]

    seen = {}
    q = deque([(0, 0)])
    while q:
        x, k = q.popleft()
        if x in seen:
            continue
        seen[x] = k

        for button in input:
            if (y := f(x, button)) <= 9999:
                q.append((y, k + 1))

    s1 = sum(x for x, k in seen.items() if k <= 3)
    s2 = sum(seen.keys())

    print(s1)
    print(s2)


main()

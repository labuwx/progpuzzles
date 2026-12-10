#!/usr/bin/env python3


from collections import deque


def tadd(a, b, t=1):
    return tuple(ai + t * bi for ai, bi in zip(a, b))


def inv(a):
    return tuple(-ai for ai in a)


D_up = (0, -1)
D_down = (0, 1)
D_left = (-1, 0)
D_right = (1, 0)

dirs = {D_up, D_down, D_left, D_right}
c2d = {
    '|': {D_up, D_down},
    '-': {D_left, D_right},
    'F': {D_down, D_right},
    '7': {D_down, D_left},
    'L': {D_up, D_right},
    'J': {D_up, D_left},
}

d2t = {
    frozenset({D_up, D_down}): 2,
    frozenset({D_left, D_right}): 3,
    frozenset({D_down, D_right}): 5,
    frozenset({D_down, D_left}): 7,
    frozenset({D_up, D_right}): 11,
    frozenset({D_up, D_left}): 13,
}


def timer(tiles):
    s = 0
    for (x, y), (ds_fix, ds_pos) in tiles.items():
        if len(ds_fix) != 2:
            continue
        s += (1 + y + 1000 * x) * d2t[frozenset(ds_fix)]
    return s


def determ(tiles):
    q = deque(tiles.keys())
    while q:
        crd = q.popleft()
        if crd not in tiles:
            continue

        ds_fix, ds_pos = tiles[crd]
        if len(ds_fix) >= 2:
            assert len(ds_fix) == 2
            assert len(ds_pos) == 0
            continue

        ds_fix_, ds_pos_ = set(ds_fix), set()
        for d in ds_pos:
            crn = tadd(crd, d)
            if crn not in tiles or inv(d) not in (tiles[crn][0] | tiles[crn][1]):
                continue
            if inv(d) in tiles[crn][0]:
                ds_fix_.add(d)
            else:
                ds_pos_.add(d)

        if len(ds_fix_) + len(ds_pos_) <= 2:
            ds_fix_ |= ds_pos_

        if len(ds_fix_) == 2:
            ds_pos_ = set()

        tiles[crd] = (ds_fix_, ds_pos_)

        if len(ds_pos_) < len(ds_pos):
            q.extend(tadd(crd, d) for d in dirs)

    return tiles


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = input.strip().splitlines()

    tiles = {}
    for y, l in enumerate(input):
        for x, c in enumerate(l):
            if c in c2d:
                tiles[(x, y)] = (c2d[c], set())
            elif c == '.':
                tiles[(x, y)] = (set(), dirs)

    determ(tiles)
    s1 = timer(tiles)

    print(s1)
    # print(s2)


main()

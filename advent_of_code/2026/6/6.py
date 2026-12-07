#!/usr/bin/env python3

from collections import defaultdict, deque


def bfs(nbrs, u0):
    q = deque([(u0, 0)])
    visited = {}
    while q:
        u, d = q.popleft()
        if u in visited:
            continue
        visited[u] = d
        q.extend((v, d + 1) for v in nbrs[u])
    return visited


def tadd(a, b, t=1):
    return tuple(ai + t * bi for ai, bi in zip(a, b))


def f(v, k):
    vx, vy = v
    k1, k2, k3 = k % 2, (k % 4) // 2, (k % 8) // 4

    vv = (((-1) ** k1) * vx, ((-1) ** k2) * vy)
    if k3:
        vv = (vv[1], vv[0])
    return vv


def main():
    # fmt: off
    input, rpp, L = open('input').read(), [(47, 30), (29, 59), (56, 35)], 2026
    # input, rpp, L = open('input_test').read(), [(11, 20), (10, 22), (12, 20)], 7
    # fmt: on
    input = input.strip().splitlines()
    rpos1, rpos2, rpos3 = rpp

    nbrs = defaultdict(set)
    for l in input:
        u, vv = l.split('-')
        u = int(u)
        for v in vv.split(','):
            v = int(v)
            nbrs[u].add(v)
            nbrs[v].add(u)
    nbrs = dict(nbrs)

    corners = [u for u, nb in nbrs.items() if len(nb) == 2]
    corner_00 = corners[0]
    dist_00 = bfs(nbrs, corner_00)
    _, corner_01, corner_10, _ = sorted(corners, key=dist_00.get)
    dist_01, dist_10 = bfs(nbrs, corner_01), bfs(nbrs, corner_10)

    s1 = next(u for u in nbrs if dist_00[u] == dist_01[u] == dist_10[u])

    width, height = dist_00[corner_10], dist_00[corner_01]
    positions = {
        u: (
            (dist_00[u] + dist_01[u] - height) // 2,
            (dist_00[u] + dist_10[u] - width) // 2,
        )
        for u in nbrs
    }

    # virtual vectors
    vv2, vv3 = tadd(positions[2], positions[1], -1), tadd(
        positions[3], positions[1], -1
    )
    # real vectors
    rv2, rv3 = tadd(rpos2, rpos1, -1), tadd(rpos3, rpos1, -1)

    # find the right lin transform
    k = next(k for k in range(8) if f(vv2, k) == rv2 and f(vv3, k) == rv3)
    V = f(tadd(positions[L], positions[1], -1), k)
    rposL = tadd(rpos1, V)
    s2 = f'{rposL[0]},{rposL[1]}'

    print(s1)
    print(s2)


main()

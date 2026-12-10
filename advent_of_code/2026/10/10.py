#!/usr/bin/env python3

from collections import deque
import heapq
import math

dirs = {(0, 1), (0, -1), (1, 0), (-1, 0)}


def tadd(a, b, t=1):
    return tuple(ai + t * bi for ai, bi in zip(a, b))


def main():
    input = open('input').read()
    # input = open('input_test').read()
    input = input.strip().split('\n\n')

    regions = []
    for rs in input:
        reg, ats, shelters = set(), set(), set()
        for y, l in enumerate(rs.splitlines()):
            for x, c in enumerate(l):
                if c != '#':
                    reg.add((x, y))
                if c == '@':
                    ats.add((x, y))
                if c == 'S':
                    shelters.add((x, y))
        regions.append((reg, tuple(ats), shelters))

    s1 = s2 = 1
    for reg, ats, shelters in regions:
        dist = {crd: math.inf for crd in reg}
        for shelter in shelters:
            q = deque([(shelter, 0)])
            seen = set()
            while q:
                crd, k = q.popleft()
                if crd in seen:
                    continue
                seen.add(crd)
                dist[crd] = min(dist[crd], k)
                for d in dirs:
                    if (crn := tadd(crd, d)) in reg:
                        q.append((crn, k + 1))
        s1 *= sum(dist[crd] for crd in ats)

        # A* with the max(dist[crd]) heuristic
        q = [(max(dist[robot] for robot in ats), 0, ats)]
        seen = set()
        while q:
            _, k, crds = heapq.heappop(q)
            if crds in seen:
                continue
            if all(crd in shelters for crd in crds):
                s2 *= k
                break
            seen.add(crds)
            for d in dirs:
                crns = []
                for crd in crds:
                    crn = tadd(crd, d)
                    crns.append(crn if crn in reg else crd)
                crns = tuple(crns)
                md = max(dist[crn] for crn in crns)
                heapq.heappush(q, (md + (k + 1), k + 1, crns))

    print(s1)
    print(s2)


main()

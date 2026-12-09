"""Shortest Path Blitz solver.

Reads one case from the single .in file in the input directory and writes
one answer per query: the exact least total weight of a directed path
from s to t, or -1 when t is unreachable from s.

Method: queries are grouped by their distinct source; one binary-heap
Dijkstra runs per source and stops as soon as every target asked from
that source is settled. Edge weights are non-negative integers up to
10^12, so all arithmetic stays in exact Python integers.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]

    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    answers = [0] * q

    ebase = 3
    qbase = 3 + 3 * m

    if m == 0:
        # No edges: a node reaches only itself.
        for i in range(q):
            j = qbase + 2 * i
            answers[i] = 0 if nums[j] == nums[j + 1] else -1
    else:
        # Build CSR adjacency: offsets, then flat edge target/weight arrays.
        offsets = [0] * (n + 1)
        for k in range(m):
            offsets[nums[ebase + 3 * k] + 1] += 1
        for i in range(n):
            offsets[i + 1] += offsets[i]
        eto = [0] * m
        ew = [0] * m
        cursor = offsets[:-1]
        for k in range(m):
            u = nums[ebase + 3 * k]
            p = cursor[u]
            eto[p] = nums[ebase + 3 * k + 1]
            ew[p] = nums[ebase + 3 * k + 2]
            cursor[u] = p + 1

        # Group query indices by source.
        by_source = {}
        for i in range(q):
            j = qbase + 2 * i
            s = nums[j]
            group = by_source.get(s)
            if group is None:
                by_source[s] = [(nums[j + 1], i)]
            else:
                group.append((nums[j + 1], i))

        dist = [INF] * n
        for s, group in by_source.items():
            # Distinct targets to settle from this source.
            remaining = set()
            for t, _ in group:
                remaining.add(t)
            need = len(remaining)

            touched = [s]
            dist[s] = 0
            heap = [(0, s)]
            settled = 0
            while heap:
                d, u = heappop(heap)
                if d != dist[u]:
                    continue
                if u in remaining:
                    settled += 1
                    if settled == need:
                        # Every target's distance is final once popped;
                        # nothing left to search for from this source.
                        break
                for p in range(offsets[u], offsets[u + 1]):
                    v = eto[p]
                    nd = d + ew[p]
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        heappush(heap, (nd, v))

            for t, i in group:
                d = dist[t]
                answers[i] = -1 if d == INF else d
            for v in touched:
                dist[v] = INF

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(map(str, answers)))
        fh.write("\n")


if __name__ == "__main__":
    solve()

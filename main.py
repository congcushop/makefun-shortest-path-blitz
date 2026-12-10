#!/usr/bin/env python3
"""Entry for make.fun bounty: Shortest Path Blitz: Fastest Solver Wins"""
import os, sys
from heapq import heappush, heappop

def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n + 1)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        adj[u].append((v, w))
    queries = []
    by_src = {}
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        queries.append((s, t))
        by_src.setdefault(s, []).append(qi)
    INF = 10 ** 30
    ans = [-1] * q
    for s, qidx in by_src.items():
        targets = {queries[qi][1] for qi in qidx}
        dist = [INF] * (n + 1)
        dist[s] = 0
        pq = [(0, s)]
        remaining = set(targets)
        while pq and remaining:
            d, u = heappop(pq)
            if d != dist[u]:
                continue
            if u in remaining:
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(pq, (nd, v))
        for qi in qidx:
            t = queries[qi][1]
            if dist[t] != INF:
                ans[qi] = dist[t]
    return "\n".join(str(x) for x in ans)

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    ins = []
    try:
        ins = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    except OSError:
        ins = []
    if ins:
        for name in ins:
            with open(os.path.join(in_dir, name), "rb") as f:
                res = solve(f.read())
            oname = name[:-3] + ".out"
            with open(os.path.join(out_dir, oname), "w") as f:
                f.write(res + ("\n" if res else ""))
            try:
                os.chmod(os.path.join(out_dir, oname), 0o644)
            except OSError:
                pass
            sys.stdout.write(res + ("\n" if res else ""))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()) + "\n")

if __name__ == "__main__":
    main()

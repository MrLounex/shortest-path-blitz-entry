"""Shortest Path Blitz entry: Dijkstra once per source, stopping when its targets settle."""
import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:
        return
    n, m, q = data[0], data[1], data[2]
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u, v, w = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        if u != v:
            adj[u].append((v, w))
    queries = []
    by_source = {}
    for qi in range(q):
        s, t = data[idx], data[idx + 1]
        idx += 2
        queries.append((s, t))
        by_source.setdefault(s, set()).add(t)
    answers = {}
    inf = float("inf")
    for s, targets in by_source.items():
        remaining = {t for t in targets if t != s}
        dist = {s: 0}
        heap = [(0, s)]
        found = {s: 0}
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist.get(u):
                continue
            if u in remaining:
                found[u] = d
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist.get(v, inf):
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t in targets:
            answers[(s, t)] = found.get(t, -1)
    out = [str(answers[(s, t)]) for s, t in queries]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()

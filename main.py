# Shortest Path Blitz: Fastest Solver Wins — Akun 3 (Joy Boy Office)
# make.fun competition u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6
#
# Reads ONE case from /input/<id>.in (or $MAKEFUN_INPUT_DIR/<id>.in) and
# writes one shortest distance per query to /output/<id>.out
# (or $MAKEFUN_OUTPUT_DIR/<id>.out). Python 3.13, standard library only.
# Directed graph, non-negative integer weights; -1 when unreachable, 0 for s==t.
# Strategy: one Dijkstra (heapq) per distinct query source, stopping as soon
# as every target of that source is settled; fast bulk integer parsing.
import heapq
import os

INF = 1 << 62


def dijkstra(src, targets, adj):
    """Shortest distances from src to each node in targets (set of ints)."""
    dist = [INF] * len(adj)
    dist[src] = 0
    heap = [(0, src)]
    push = heapq.heappush
    pop = heapq.heappop
    pending = set(targets)
    found = {}
    if src in pending:
        found[src] = 0
        pending.discard(src)
    while heap and pending:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in pending:
            found[u] = d
            pending.discard(u)
            if not pending:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_files = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if len(in_files) != 1:
        raise SystemExit(f"expected exactly one .in file in {in_dir}, found {in_files}")
    case_id = in_files[0][:-3]
    with open(os.path.join(in_dir, in_files[0]), "rb") as f:
        nums = list(map(int, f.read().split()))
    if len(nums) < 3:
        raise SystemExit("input too short: expected N M Q")
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        adj[u].append((v, w))
    # Group queries by source so each distinct source costs one Dijkstra.
    by_src = {}
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        by_src.setdefault(s, []).append((t, qi))
    answers = ["-1"] * q
    for src, queries in by_src.items():
        targets = {t for t, _ in queries}
        if targets == {src}:
            # Every query from this source asks for the source itself.
            for _, qi in queries:
                answers[qi] = "0"
            continue
        found = dijkstra(src, targets, adj)
        for t, qi in queries:
            if t in found:
                answers[qi] = str(found[t])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w", encoding="utf-8") as f:
        f.write("\n".join(answers))
        if answers:
            f.write("\n")


if __name__ == "__main__":
    main()

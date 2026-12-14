import os


def mis_size(adj, nb, mask):
    """Exact maximum independent set size of the subgraph induced by mask.

    adj[v] = neighbour bitmask of v, nb[v] = adj[v] plus v itself.
    Branch and bound: degree-0/1 vertices are always taken, a greedy
    clique cover bounds what is left, and branching picks a vertex of
    maximum degree (drop it first, then take it: dropping a busy vertex
    forces its neighbours in and finds strong incumbents early).
    """
    best = 0

    def search(mask, cur):
        nonlocal best
        # Reductions: take every degree-0/1 vertex (always safe), and
        # remember a vertex of maximum degree for branching.
        while True:
            if not mask:
                if cur > best:
                    best = cur
                return
            bv = -1
            bd = -1
            take = -1
            x = mask
            while x:
                lsb = x & -x
                v = lsb.bit_length() - 1
                d = (adj[v] & mask).bit_count()
                if d <= 1:
                    take = v
                    break
                if d > bd:
                    bd = d
                    bv = v
                x ^= lsb
            if take < 0:
                break
            cur += 1
            mask &= ~nb[take]
        # Bound: greedy clique cover of what is left. Each clique holds
        # at most one independent vertex, so the count bounds the gain.
        limit = best - cur
        cnt = 0
        rest = mask
        while rest:
            cnt += 1
            if cnt > limit:
                break
            cand = rest
            while cand:
                v = cand.bit_length() - 1
                rest &= ~(1 << v)
                cand &= adj[v]
        if cnt <= limit:
            return
        # Branch on a maximum-degree vertex: drop it, then take it.
        search(mask & ~(1 << bv), cur)
        search(mask & ~nb[bv], cur + 1)

    search(mask, 0)
    return best


def cover_size(n, adj):
    """Minimum vertex cover size = n - maximum independent set size,
    summed over connected components (isolated vertices cost nothing)."""
    nb = [adj[v] | (1 << v) for v in range(n)]
    unseen = (1 << n) - 1
    total_mis = 0
    while unseen:
        lsb = unseen & -unseen
        comp = lsb
        frontier = lsb
        while frontier:
            grow = 0
            x = frontier
            while x:
                b = x & -x
                grow |= adj[b.bit_length() - 1]
                x ^= b
            frontier = grow & unseen & ~comp
            comp |= frontier
        unseen &= ~comp
        if comp & (comp - 1):
            total_mis += mis_size(adj, nb, comp)
        else:
            total_mis += 1
    return n - total_mis


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(cover_size(n, adj)))
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()

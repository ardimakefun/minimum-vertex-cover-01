import os


def solve_graph(adj, full):
    total = 0
    rest = full
    while rest:
        seed = rest & -rest
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            frontier = nxt & rest & ~comp
            comp |= frontier
        rest &= ~comp
        total += solve_comp(adj, comp)
    return total


def solve_comp(adj, full):
    # Bipartite components: MIS = n - maximum matching (Koenig).
    color0 = 0
    color1 = 0
    seen = 0
    rest = full
    bip = True
    while rest and bip:
        seed = rest & -rest
        frontier = seed
        color0 |= seed
        seen |= seed
        turn = 1
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= adj[b.bit_length() - 1]
                f ^= b
            nxt &= full
            if turn:
                if nxt & color0:
                    bip = False
                    break
                new = nxt & ~seen
                color1 |= new
            else:
                if nxt & color1:
                    bip = False
                    break
                new = nxt & ~seen
                color0 |= new
            seen |= new
            frontier = new
            turn ^= 1
        rest = full & ~seen
    if bip:
        match_r = {}

        def try_k(u, seen_set):
            nb = adj[u] & full
            while nb:
                b = nb & -nb
                w = b.bit_length() - 1
                if w not in seen_set:
                    seen_set.add(w)
                    if w not in match_r or try_k(match_r[w], seen_set):
                        match_r[w] = u
                        return True
                nb ^= b
            return False

        matching = 0
        mm = color0
        while mm:
            b = mm & -mm
            if try_k(b.bit_length() - 1, set()):
                matching += 1
            mm ^= b
        return full.bit_count() - matching
    return solve_general(adj, full)


def solve_general(adj, full):
    bc = int.bit_count
    # Greedy minimum-degree independent set: incumbent lower bound.
    best = 0
    m = full
    while m:
        bv = -1
        bd = 99
        mm = m
        while mm:
            b = mm & -mm
            v = b.bit_length() - 1
            d = bc(adj[v] & m)
            if d < bd:
                bd = d
                bv = v
                if d == 0:
                    break
            mm ^= b
        best += 1
        m &= ~(adj[bv] | (1 << bv))
    box = [best]

    def rec(mask, cur):
        while True:
            if not mask:
                if cur > box[0]:
                    box[0] = cur
                return
            # One pass: greedy clique-cover bound (MIS upper bound) merged
            # with the degree scan for reductions and the branch vertex.
            limit = box[0] - cur
            cnt = 0
            rest = mask
            bv = -1
            bd = -1
            leaf = -1
            leaf_nb = 0
            while rest:
                cnt += 1
                if cnt > limit and leaf < 0 and bv >= 0:
                    mm = rest
                    while mm:
                        b = mm & -mm
                        v = b.bit_length() - 1
                        nb = adj[v] & mask
                        d = bc(nb)
                        if d <= 1 and leaf < 0:
                            leaf = v
                            leaf_nb = nb
                        if d > bd:
                            bd = d
                            bv = v
                        mm ^= b
                    break
                b = rest & -rest
                v = b.bit_length() - 1
                nb = adj[v] & mask
                d = bc(nb)
                if d <= 1 and leaf < 0:
                    leaf = v
                    leaf_nb = nb
                if d > bd:
                    bd = d
                    bv = v
                cand = adj[v] & rest
                rest ^= b
                while cand:
                    b2 = cand & -cand
                    u = b2.bit_length() - 1
                    nb2 = adj[u] & mask
                    d2 = bc(nb2)
                    if d2 <= 1 and leaf < 0:
                        leaf = u
                        leaf_nb = nb2
                    if d2 > bd:
                        bd = d2
                        bv = u
                    rest ^= b2
                    cand &= adj[u]
            if cnt <= limit:
                return
            if leaf >= 0:
                cur += 1
                mask &= ~((1 << leaf) | leaf_nb)
                continue
            break
        b = 1 << bv
        rec(mask & ~(adj[bv] | b), cur + 1)
        rec(mask ^ b, cur)

    rec(full, 0)
    return box[0]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    it = iter(map(int, data.split()))
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(n - solve_graph(adj, (1 << n) - 1)))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


main()

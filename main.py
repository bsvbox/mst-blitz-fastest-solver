import os

# Minimum Spanning Tree Blitz: fastest solver.
# Reads the graph from the single file in /input and writes the MST total
# (or -1 when disconnected) to /output/<id>.out. Kruskal + union-find.

def main():
    names = os.listdir("/input")
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Parallel arrays via C-level slicing; sort edge indices by weight
        # with a C key function. This beats sorting (w, u, v) tuples and
        # beats packing ints, on dense, repeated-weight and sparse cases.
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        order = sorted(range(m), key=ws.__getitem__)
        parent = list(range(n))
        rank = [0] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
            # find root of u, path halving, inlined
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # find root of v, path halving, inlined
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if rank[ru] < rank[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                if rank[ru] == rank[rv]:
                    rank[ru] += 1
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(ans) + "\n")

main()

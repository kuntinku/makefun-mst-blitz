# Minimum Spanning Tree Blitz — fast exact Kruskal solver.
# Reads one graph from /input/<id>.in, writes the MST total weight
# (or -1 when disconnected) to /output/<id>.out. Python 3.13 stdlib only.
# Under the kit's process driver the mounts are passed as
# MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR; on the server they are /input
# and /output, which are the defaults here.
import os

in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
name = os.listdir(in_dir)[0]
a = list(map(int, open(in_dir + '/' + name, 'rb').read().split()))
n, m = a[0], a[1]

if n == 1:
    ans = 0
else:
    # Edges as (weight, u, v); slicing + zip keeps tuple building in C.
    edges = sorted(zip(a[4::3], a[2::3], a[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # find(v) with path halving
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            # union by size
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1

open(out_dir + '/' + name[:-2] + 'out', 'w').write(str(ans) + '\n')

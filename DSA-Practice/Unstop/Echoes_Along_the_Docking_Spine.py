"""
Problem   : Echoes Along the Docking Spine
Platform  : Unstop 
Link      : https://unstop.com/code/practice/676424
Date      : 2026-12-06
Difficulty: Hard
Topics    : Graph, BFS, Shortest Path, DSU, implicit directed graph

Approach  :
  - Nodes are sorted by position, so the nodes node u can reach (|pos - pos[u]| <= rad[u])
    form a contiguous index range [left, right], found with binary search.
  - Run BFS from the source. A "next unvisited" DSU (path compression) skips
    visited nodes, so each node is discovered exactly once.
  - Counting shortest paths: for each level, collect the newly found nodes, then add
    each frontier node's way-count over its range with a difference array
    and prefix sum. Each new node gets the sum of ways from all frontier
    nodes that cover it (mod 1e9+7).
  - Output: shortest round per node (-1 if unreachable), then the number of
    shortest ways per node.

Complexity:
  Time  : O(N log N), from the binary searches, the sort of found nodes, and near-linear DSU work
  Space : O(N)
"""


# ------------------------------------------------------ Solution -----------------------------------------------------


import sys
from bisect import bisect_left as bl, bisect_right as br

def solve():
    data = sys.stdin.buffer.read().split()
    total = int(data[0])
    src = int(data[1]) - 1
    MOD = 1000000007
    pos = data[2::2]
    rad = data[3::2]
    pos = [int(t) for t in pos[:total]]
    rad = [int(t) for t in rad[:total]]
    rounds = [-1] * total
    ways = [0] * total
    jump = list(range(total + 2))
    def locate(i):
        root = i
        while jump[root] != root:
            root = jump[root]
        while jump[i] != root:
            jump[i], i = root, jump[i]
        return root
    jump[src] = src + 1
    rounds[src] = 0
    ways[src] = 1
    frontier = [src]
    depth = 0
    while frontier:
        depth += 1
        spans = []
        found = []
        for u in frontier:
            left = bl(pos, pos[u] - rad[u])
            right = br(pos, pos[u] + rad[u]) - 1
            spans.append((left, right, ways[u]))
            k = locate(left)
            while k <= right:
                found.append(k)
                jump[k] = k + 1
                k = locate(k + 1)
        if not found:
            break
        found.sort()
        delta = [0] * (len(found) + 1)
        for left, right, w in spans:
            a = bl(found, left)
            b = br(found, right)
            if a < b:
                delta[a] += w
                delta[b] -= w
        run = 0
        for idx, node in enumerate(found):
            run += delta[idx]
            run %= MOD
            rounds[node] = depth
            ways[node] = run
        frontier = found
    sys.stdout.write(" ".join(map(str, rounds)) + "\n")
    sys.stdout.write(" ".join(map(str, ways)) + "\n")

solve()

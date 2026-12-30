"""
Problem   : Inspection Kits Along the Sundarban Supply Line
Platform  : Unstop 
Link      : https://unstop.com/code/practice/682167
Date      : 2026-12-30
Difficulty: Hard
Topics    : Persistent Segment Tree, Tree, Coordinate Compression, Range Query

Approach
--------
- Nodes are sorted by (kVA, id) to get a unique rank per node (coordinate compression).
- Each node gets a persistent segment tree version equal to its root-to-node path,
  built from its parent's version with one point insert (count + sum per rank).
  The tree is traversed iteratively to avoid recursion limits.
- For a query (u, v, kits), the path u..v is the difference of two versions:
  ver[v] - ver[parent(u)]. kits is capped at the path length.
- Descend the difference tree to pick the `kits` largest kVA values on the path.
  If the right (larger) child holds fewer than `kits` nodes, take all of it, subtract
  its count and go left. Otherwise go right.
- The answer is the sum of the chosen values and the smallest value among them
  (the k-th largest).

Complexity
----------
Time  : O((N + Q) log N)   (sort, N persistent inserts, Q descents)
Space : O(N log N)         (about N * (log N + 1) persistent nodes, in typed arrays)
"""


# ------------------------------------------ Solution -----------------------------------------------------------


import sys
from array import array

def run():
    tok = sys.stdin.buffer.read().split()
    N, Q = int(tok[0]), int(tok[1])
    up = [0] * (N + 1)
    kva = [0] * (N + 1)
    cursor = 2
    for _ in range(N):
        sid = int(tok[cursor])
        up[sid] = int(tok[cursor + 1])
        kva[sid] = int(tok[cursor + 2])
        cursor += 3
    ranked = sorted(range(1, N + 1), key=lambda z: (kva[z], z))
    slot = [0] * (N + 1)
    val_at = [0] * N
    for i, z in enumerate(ranked):
        slot[z] = i
        val_at[i] = kva[z]
    LEFT = array('i', [0])
    RIGHT = array('i', [0])
    CNT = array('i', [0])
    TOT = array('q', [0])

    def clone(src, extra):
        LEFT.append(LEFT[src])
        RIGHT.append(RIGHT[src])
        CNT.append(CNT[src] + 1)
        TOT.append(TOT[src] + extra)
        return len(LEFT) - 1

    def put(base, pos, extra):
        top = clone(base, extra)
        cur, lo, hi = top, 0, N - 1
        while lo < hi:
            mid = (lo + hi) >> 1
            if pos > mid:
                nb = RIGHT[base]
                fresh = clone(nb, extra)
                RIGHT[cur] = fresh
                lo = mid + 1
            else:
                nb = LEFT[base]
                fresh = clone(nb, extra)
                LEFT[cur] = fresh
                hi = mid
            base = nb
            cur = fresh
        return top
    head = [0] * (N + 1)
    nxt = [0] * (N + 1)
    plant = 0
    for z in range(1, N + 1):
        if up[z] == 0:
            plant = z
        else:
            nxt[z] = head[up[z]]
            head[up[z]] = z
    ver = [0] * (N + 1)
    ver[plant] = put(0, slot[plant], kva[plant])
    pile = [plant]
    while pile:
        cur = pile.pop()
        c = head[cur]
        while c:
            ver[c] = put(ver[cur], slot[c], kva[c])
            pile.append(c)
            c = nxt[c]
    out = []
    for _ in range(Q):
        u = int(tok[cursor])
        v = int(tok[cursor + 1])
        kits = int(tok[cursor + 2])
        cursor += 3
        a = ver[v]
        b = ver[up[u]]
        length = CNT[a] - CNT[b]
        if kits > length:
            kits = length
        lo, hi = 0, N - 1
        total = 0
        while lo < hi:
            mid = (lo + hi) >> 1
            ra = RIGHT[a]
            rb = RIGHT[b]
            here = CNT[ra] - CNT[rb]
            if kits > here:
                total += TOT[ra] - TOT[rb]
                kits -= here
                a = LEFT[a]
                b = LEFT[b]
                hi = mid
            else:
                a = ra
                b = rb
                lo = mid + 1
        total += TOT[a] - TOT[b]
        out.append("%d %d" % (total, val_at[lo]))
    sys.stdout.write("\n".join(out) + "\n")

run()

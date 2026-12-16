"""
Problem    : Halcyon Trench Buoy Sweeps
Platform   : Unstop 
Link       : https://unstop.com/code/practice/680100
Date       : 2026-12-16
Difficulty : Hard
Topics     : Offline Queries, Fenwick Tree, Segment Tree, Sorting, Euler Tour

Query (v, r): over nodes in v's subtree with depth <= depth[v] + r, report
the count, total load and heaviest node (ties go to the smallest index).

Approach:
  1. Flatten the tree with an iterative DFS, so each subtree is a
     contiguous range [slot[v], slot[v] + span[v]).
  2. Sort queries by depth limit and activate nodes layer by layer.
  3. A Fenwick tree stores (load << 18 | 1), giving range sum and count
     from one structure.
  4. An iterative max segment tree stores (load << 18 | MSK - node), so
     the maximum also resolves ties toward the smallest index.

Time  : O((N + Q) log N + Q log Q)
Space : O(N + Q)

Note  : The 18-bit packing assumes N <= 262,143.
"""


# ------------------------------------------------------- Solution --------------------------------------------------------------


import sys

def run():
    tok = sys.stdin.buffer.read().split()
    N = int(tok[0])
    SH = 18
    MSK = (1 << SH) - 1
    load = [0] * (N + 1)
    up = [0] * (N + 1)
    load[1] = int(tok[1])
    kids = [[] for _ in range(N + 1)]
    p = 2
    for b in range(2, N + 1):
        u = int(tok[p]); load[b] = int(tok[p + 1]); p += 2
        up[b] = u
        kids[u].append(b)
    Q = int(tok[p]); p += 1
    tier = [0] * (N + 1)
    slot = [0] * (N + 1)
    walk = []
    stk = [1]
    while stk:
        x = stk.pop()
        slot[x] = len(walk)
        walk.append(x)
        t = tier[x] + 1
        for c in kids[x]:
            tier[c] = t
            stk.append(c)
    span = [1] * (N + 1)
    for x in reversed(walk):
        if x != 1:
            span[up[x]] += span[x]
    deepest = max(tier)
    layer = [[] for _ in range(deepest + 1)]
    for x in range(1, N + 1):
        layer[tier[x]].append(x)
    qs = []
    for i in range(Q):
        v = int(tok[p]); r = int(tok[p + 1]); p += 2
        lim = tier[v] + r
        if lim > deepest:
            lim = deepest
        qs.append((lim, i, v))
    qs.sort()
    fen = [0] * (N + 2)
    half = N
    seg = [-1] * (2 * half)
    out = [None] * Q
    cur = -1
    for lim, i, v in qs:
        while cur < lim:
            cur += 1
            for x in layer[cur]:
                s = slot[x]
                packed = (load[x] << SH) | 1
                j = s + 1
                while j <= N:
                    fen[j] += packed
                    j += j & -j
                key = (load[x] << SH) | (MSK - x)
                k = s + half
                while k >= 1 and seg[k] < key:
                    seg[k] = key
                    k >>= 1
        lo = slot[v]
        hi = lo + span[v]  
        tot = 0
        j = hi
        while j > 0:
            tot += fen[j]
            j -= j & -j
        j = lo
        while j > 0:
            tot -= fen[j]
            j -= j & -j
        best = -1
        a = lo + half
        b = hi + half
        while a < b:
            if a & 1:
                if seg[a] > best:
                    best = seg[a]
                a += 1
            if b & 1:
                b -= 1
                if seg[b] > best:
                    best = seg[b]
            a >>= 1
            b >>= 1
        out[i] = "buoys=%d total=%d heaviest=%d" % (tot & MSK, tot >> SH, MSK - (best & MSK))
    sys.stdout.write("\n".join(out) + "\n")

run()

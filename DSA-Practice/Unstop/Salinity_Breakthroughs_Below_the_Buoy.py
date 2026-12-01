"""
Problem   : Salinity Breakthroughs Below the Buoy
Platform  : Unstop 
Link      : https://unstop.com/code/practice/675061
Date      : 2026-12-01
Difficulty: Hard
Topics    : Tree, Euler Tour, Fenwick Tree (BIT), Offline Queries, Monotonic Stack

Approach:
  For each query (s, x), count nodes in the subtree of s whose reading is <= x
  and that strictly exceed every reading above them on the path from s.
  1. Iterative DFS from the buoy (root) assigns Euler tour times t_in/t_out,
     so every subtree is a contiguous range.
  2. During the DFS, a monotonic stack of non-increasing readings along the
     root path gives blocker[v], the nearest ancestor with reading >= rd[v],
     found by binary search. Each push overwrites one slot and saves the old
     value, so it is undone in O(1) when the DFS leaves the node.
  3. Queries are sorted by x and nodes by reading (offline). When a node t
     becomes active (rd[t] <= x), BIT += 1 at t_in[t] and -= 1 at
     t_in[blocker[t]]. This cancels t from any subtree that also contains
     its blocker.
  4. Each answer is a range sum over [t_in[s], t_out[s]].

Time  : O((N + Q) log N)
Space : O(N + Q)
"""


# --------------------------------------------------- Solution ----------------------------------------------------------------


import sys
from bisect import bisect_right

def main():
    raw = sys.stdin.buffer.read().split()
    n, q = int(raw[0]), int(raw[1])
    up = [0] * (n + 1)
    rd = [0] * (n + 1)
    p = 2
    for i in range(1, n + 1):
        up[i] = int(raw[p])
        rd[i] = int(raw[p + 1])
        p += 2
    head = [0] * (n + 1)
    link = [0] * (n + 1)
    buoy = 0
    for i in range(1, n + 1):
        f = up[i]
        if f == 0:
            buoy = i
        else:
            link[i] = head[f]
            head[f] = i
    t_in = [0] * (n + 1)
    t_out = [0] * (n + 1)
    blocker = [0] * (n + 1)
    slot_node = [0] * (n + 2)
    slot_neg = [0] * (n + 2)    
    bk_pos = [0] * (n + 1)
    bk_node = [0] * (n + 1)
    bk_neg = [0] * (n + 1)
    bk_sz = [0] * (n + 1)
    size = 0
    clock = 0
    work = [buoy]
    while work:
        v = work.pop()
        if v > 0:
            clock += 1
            t_in[v] = clock
            k = bisect_right(slot_neg, -rd[v], 0, size)
            blocker[v] = slot_node[k - 1] if k > 0 else 0
            bk_pos[v] = k
            bk_node[v] = slot_node[k]
            bk_neg[v] = slot_neg[k]
            bk_sz[v] = size
            slot_node[k] = v
            slot_neg[k] = -rd[v]
            size = k + 1
            work.append(~v)
            c = head[v]
            while c:
                work.append(c)
                c = link[c]
        else:
            v = ~v
            t_out[v] = clock
            k = bk_pos[v]
            slot_node[k] = bk_node[v]
            slot_neg[k] = bk_neg[v]
            size = bk_sz[v]
    qs = [0] * q
    qx = [0] * q
    for i in range(q):
        qs[i] = int(raw[p])
        qx[i] = int(raw[p + 1])
        p += 2
    by_ceiling = sorted(range(q), key=qx.__getitem__)
    by_reading = sorted(range(1, n + 1), key=rd.__getitem__)
    tree = [0] * (n + 2)
    res = [0] * q
    ptr = 0
    for qi in by_ceiling:
        lim = qx[qi]
        while ptr < n and rd[by_reading[ptr]] <= lim:
            t = by_reading[ptr]
            ptr += 1
            i = t_in[t]
            while i <= n:
                tree[i] += 1
                i += i & -i
            b = blocker[t]
            if b:
                i = t_in[b]
                while i <= n:
                    tree[i] -= 1
                    i += i & -i
        s = qs[qi]
        hi = t_out[s]
        lo = t_in[s] - 1
        tot = 0
        while hi > 0:
            tot += tree[hi]
            hi -= hi & -hi
        while lo > 0:
            tot -= tree[lo]
            lo -= lo & -lo
        res[qi] = tot
    sys.stdout.write(" ".join(map(str, res)) + "\n")

main()

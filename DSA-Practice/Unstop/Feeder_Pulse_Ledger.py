"""
Problem   : Feeder Pulse Ledger (Unstop)
Link      : https://unstop.com/code/practice/682567
Date      : 2026-12-25
Difficulty: Hard
Topics    : Tree, DFS, Fenwick Tree, LCA

Approach  :
  - Lay out nodes in DFS order using subtree sizes (no recursion), so each
    node gets a tin index; also track weighted depth (wd) and level (lv).
  - Distances come from an O(1) LCA: a sparse table over (level, parent)
    in DFS order, where the minimum in the range (tin[a]+1 .. tin[b]) gives
    the LCA as the parent of the shallowest node.
  - Keep the active nodes in a Fenwick tree indexed by tin. On each toggle,
    find the predecessor and successor in DFS order (cyclically) with
    prefix-sum + k-th element descent.
  - Maintain the length of the closed tour over active nodes in DFS order.
    Inserting or removing x changes it by
    dist(pred, x) + dist(x, succ) - dist(pred, succ).
  - The answer after each event is tour_length // 2, which is the total
    edge weight of the minimal subtree connecting all active nodes.

Complexity:
  Time  : O(n log n) preprocessing + O(log n) per event -> O(n log n + q log n)
  Space : O(n log n) for the sparse table, O(n) for everything else
"""


# ------------------------------------------------- Solution ---------------------------------------------


import sys

def main():
    tok = sys.stdin.buffer.read().split()
    n = int(tok[0])
    par = [0] * (n + 1)
    wt = [0] * (n + 1)
    c = 1
    for i in range(2, n + 1):
        par[i] = int(tok[c]); wt[i] = int(tok[c + 1]); c += 2
    q = int(tok[c]); c += 1
    evs = tok[c:c + q]
    sz = [1] * (n + 1)
    for i in range(n, 1, -1):
        sz[par[i]] += sz[i]
    tin = [0] * (n + 1)
    nxt = [0] * (n + 1)
    wd = [0] * (n + 1)
    lv = [0] * (n + 1)
    nxt[1] = 1
    for i in range(2, n + 1):
        p = par[i]
        tin[i] = nxt[p]
        nxt[p] += sz[i]
        nxt[i] = tin[i] + 1
        wd[i] = wd[p] + wt[i]
        lv[i] = lv[p] + 1
    BIG = n + 1
    who = [0] * n       
    for i in range(1, n + 1):
        who[tin[i]] = i
    base = [0] * n
    for pos in range(1, n):
        v = who[pos]
        base[pos] = lv[v] * BIG + par[v]
    table = [base]
    j = 1
    while (1 << j) <= n:
        prev = table[-1]
        h = 1 << (j - 1)
        cur = [min(prev[x], prev[x + h]) for x in range(n - (1 << j) + 1)]
        table.append(cur)
        j += 1

    def dist(a, b):
        if a == b:
            return 0
        u = tin[a]; v = tin[b]
        if u > v:
            u, v = v, u
        lo = u + 1
        k = (v - lo + 1).bit_length() - 1
        t = table[k]
        x = t[lo]; y = t[v - (1 << k) + 1]
        if y < x:
            x = y
        return wd[a] + wd[b] - 2 * wd[x % BIG]

    fw = [0] * (n + 1)
    top = 1
    while top * 2 <= n:
        top *= 2

    def bump(i, d):
        while i <= n:
            fw[i] += d
            i += i & -i

    def pref(i):
        s = 0
        while i > 0:
            s += fw[i]
            i -= i & -i
        return s

    def kth(k):
        pos = 0
        step = top
        while step:
            nx = pos + step
            if nx <= n and fw[nx] < k:
                pos = nx
                k -= fw[nx]
            step >>= 1
        return pos + 1  
    on = [False] * (n + 1)
    cnt = 0
    total = 0
    out = []
    for e in evs:
        x = int(e)
        px = tin[x] + 1
        if not on[x]:
            if cnt == 0:
                total = 0
            else:
                r = pref(px)        
                pr = who[kth(r) - 1] if r > 0 else who[kth(cnt) - 1]
                sc = who[kth(r + 1) - 1] if r < cnt else who[kth(1) - 1]
                total += dist(pr, x) + dist(x, sc) - dist(pr, sc)
            bump(px, 1)
            on[x] = True
            cnt += 1
        else:
            bump(px, -1)
            on[x] = False
            cnt -= 1
            if cnt == 0:
                total = 0
            else:
                r = pref(px)      
                pr = who[kth(r) - 1] if r > 0 else who[kth(cnt) - 1]
                sc = who[kth(r + 1) - 1] if r < cnt else who[kth(1) - 1]
                total -= dist(pr, x) + dist(x, sc) - dist(pr, sc)
        out.append(total // 2)
    sys.stdout.write("\n".join(map(str, out)) + "\n")

main()

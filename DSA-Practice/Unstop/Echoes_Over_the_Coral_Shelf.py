"""
Problem   : Echoes Over the Coral Shelf
Platform  : Unstop 
Link      : https://unstop.com/code/practice/677192
Date      : 2026-12-11
Difficulty: Hard
Topics    : Monotonic Stack, Fenwick Tree, Range Updates, Prefix Sum

Approach:
  For each query (lo, hi), the answer is the sum of (max - min) over every
  subarray inside [lo, hi]. Solved offline:
  1. Group queries by right endpoint `hi` and sweep r = 1..n.
  2. Two monotonic stacks (max and min) track, for every left index l,
     the value max(l..r) - min(l..r). When r advances, popped stack blocks
     become range updates (difference of old and new max/min).
  3. Four Fenwick trees support range add plus a *historical* range sum,
     i.e. the sum over all r' <= r of f(l, r'), using the time-weighted
     trick (updates carry weight -e*(t-1)). Positions > r are cancelled
     with a push at r+1, so unborn subarrays contribute 0.
  4. Answer = prefix(r) - prefix(lo - 1) at time r = hi.

Time  : O((N + Q) log N), as each element is pushed/popped once per stack
        (amortized O(N) range updates), each costing O(log N)
Space : O(N + Q)
"""


# ----------------------------------------------------- Solution ---------------------------------------------------------------


import sys

def main():
    tok = sys.stdin.buffer.read().split()
    ptr = 0
    dives = int(tok[ptr]); ptr += 1
    vals = [0]
    for _ in range(dives):
        cnt = int(tok[ptr]); ptr += 1
        vals.extend(map(int, tok[ptr:ptr + cnt]))
        ptr += cnt
    n = len(vals) - 1
    qn = int(tok[ptr]); ptr += 1
    bucket = [[] for _ in range(n + 1)]
    lows = [0] * qn
    for idx in range(qn):
        lo = int(tok[ptr]); hi = int(tok[ptr + 1]); ptr += 2
        lows[idx] = lo
        bucket[hi].append(idx)
    size = n + 2
    T1 = [0] * (size + 1)  
    T2 = [0] * (size + 1)   
    T3 = [0] * (size + 1)  
    T4 = [0] * (size + 1) 

    def push(p, e, t):
        if e == 0:
            return
        w = -e * (t - 1)
        ep = e * p
        wp = w * p
        while p <= size:
            T1[p] += e
            T2[p] += ep
            T3[p] += w
            T4[p] += wp
            p += p & -p

    def prefix(x, t):
        s1 = s2 = s3 = s4 = 0
        y = x
        while y > 0:
            s1 += T1[y]
            s2 += T2[y]
            s3 += T3[y]
            s4 += T4[y]
            y -= y & -y
        return t * ((x + 1) * s1 - s2) + ((x + 1) * s3 - s4)
    res = [0] * qn
    hiStack = []   
    loStack = []   
    for r in range(1, n + 1):
        v = vals[r]
        begin = r
        segs = []
        while hiStack and hiStack[-1][1] <= v:
            st, m = hiStack.pop()
            segs.append((st, v - m))
            begin = st
        segs.reverse()
        prev = 0
        for st, d in segs:
            push(st, d - prev, r)
            prev = d
        push(r, v - prev, r)
        push(r + 1, -v, r)
        hiStack.append((begin, v))
        begin = r
        segs = []
        while loStack and loStack[-1][1] >= v:
            st, m = loStack.pop()
            segs.append((st, m - v))
            begin = st
        segs.reverse()
        prev = 0
        for st, d in segs:
            push(st, d - prev, r)
            prev = d
        push(r, -v - prev, r)
        push(r + 1, v, r)
        loStack.append((begin, v))
        for idx in bucket[r]:
            lo = lows[idx]
            res[idx] = prefix(r, r) - prefix(lo - 1, r)
    out = []
    bestVal = -1
    bestPos = 0
    ends = [0] * qn
    for e in range(1, n + 1):
        for idx in bucket[e]:
            ends[idx] = e
    for idx in range(qn):
        s = res[idx]
        out.append("Span %d to %d: %d" % (lows[idx], ends[idx], s))
        if s > bestVal:
            bestVal = s
            bestPos = idx + 1
    out.append("Heaviest inspection: #%d with total %d" % (bestPos, bestVal))
    sys.stdout.write("\n".join(out) + "\n")

main()

"""
Problem    : Observatory Target Screen
Platform   : Unstop 
Link       : https://unstop.com/code/practice/681076
Date       : 2026-12-21
Difficulty : Hard
Topics     : Range Add with Maximum, Top-K Extraction, Sorted Lookup,
             Best-First Expansion, Priority Queue

Approach
  1. Sort records by name, so each prefix maps to a contiguous range,
     found with two binary searches ([prefix, prefix + '{')).
  2. Keep a max segment tree with non-propagated lazy adds. Each node
     stores its subtree maximum and the leftmost position achieving it.
  3. BOOST: range-add over the prefix range, then recompute the
     boundary ancestors.
  4. Top-K: seed a heap with the O(log n) nodes covering the range and
     expand the best node until k leaves are popped. Ties go to the
     lexicographically smaller name.

Complexity (n = records, L = name length, k = results requested)
  Build : O(L * n log n) for sorting, O(n) for the tree
  BOOST : O(L log n)
  Top-K : O(L log n + k log n * log(k log n)), plus output
  Space : O(n * L) for data and tree, O((k + 1) log n) per query heap

Assumes name characters sort before '{' (e.g. letters and digits).
"""


# ----------------------------------------------- Solution -----------------------------------------------------------------


import sys
from bisect import bisect_left
from heapq import heapify, heappush, heappop

def main():
    rd = sys.stdin.buffer.read().split()
    n = int(rd[0]); q = int(rd[1])
    p = 2
    rows = []
    for _ in range(n):
        rows.append((rd[p].decode(), int(rd[p + 1])))
        p += 2
    rows.sort()
    names = [r[0] for r in rows]
    N = 1
    while N < n:
        N <<= 1
    NEG = -4 * 10 ** 18
    val = [NEG] * (2 * N)
    pos = [0] * (2 * N)
    lazy = [0] * (2 * N)
    for i in range(n):
        val[N + i] = rows[i][1]
        pos[N + i] = i
    for i in range(N - 1, 0, -1):
        a = 2 * i
        if val[a] >= val[a + 1]:
            val[i] = val[a]; pos[i] = pos[a]
        else:
            val[i] = val[a + 1]; pos[i] = pos[a + 1]
    out = []
    for _ in range(q):
        kind = rd[p]; code = rd[p + 1].decode(); num = int(rd[p + 2])
        p += 3
        lo = bisect_left(names, code)
        hi = bisect_left(names, code + '{')
        if kind == b'BOOST':
            if lo >= hi:
                continue
            l = lo + N
            r = hi + N
            l0 = l
            r0 = r - 1
            while l < r:
                if l & 1:
                    val[l] += num; lazy[l] += num
                    l += 1
                if r & 1:
                    r -= 1
                    val[r] += num; lazy[r] += num
                l >>= 1
                r >>= 1
            for start in (l0, r0):
                i = start >> 1
                while i:
                    a = 2 * i
                    if val[a] >= val[a + 1]:
                        val[i] = val[a] + lazy[i]; pos[i] = pos[a]
                    else:
                        val[i] = val[a + 1] + lazy[i]; pos[i] = pos[a + 1]
                    i >>= 1
        else:
            if lo >= hi:
                out.append("none")
                continue
            k = min(num, hi - lo)
            heap = []
            st = [(1, 0, N, 0)]
            while st:
                nd, nl, nr, off = st.pop()
                if lo <= nl and nr <= hi:
                    heap.append((-(val[nd] + off), pos[nd], nd, off + lazy[nd]))
                elif nl < hi and lo < nr:
                    mid = (nl + nr) >> 1
                    o2 = off + lazy[nd]
                    st.append((2 * nd, nl, mid, o2))
                    st.append((2 * nd + 1, mid, nr, o2))
            heapify(heap)
            res = []
            while len(res) < k:
                negv, ps, nd, co = heappop(heap)
                if nd >= N:
                    res.append(names[ps] + "=" + str(-negv))
                else:
                    c = 2 * nd
                    heappush(heap, (-(val[c] + co), pos[c], c, co + lazy[c]))
                    c += 1
                    heappush(heap, (-(val[c] + co), pos[c], c, co + lazy[c]))
            out.append(" ".join(res))
    sys.stdout.write("\n".join(out) + "\n")

main()

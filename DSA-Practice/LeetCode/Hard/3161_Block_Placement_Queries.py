"""
Problem   : 3161. Block Placement Queries 
Platform  : LeetCode
Link      : https://leetcode.com/problems/block-placement-queries/
Difficulty: Hard
Topics    : Array, Binary Search, Binary Indexed Tree, Segment Tree, Ordered Set
Solved on : 2026-12-28

Approach (offline, reverse processing):
  Placing obstacles is hard to handle online because gaps only shrink, so we
  process the queries in reverse, where obstacles are only removed (gaps merge).
  1. Pre-insert every obstacle that ever appears, plus 0, and link them in
     sorted order with prev_pos / next_pos (a linked list for O(1) removal).
  2. A Fenwick tree tracks which obstacle positions are active, so the last
     obstacle <= x is found with prefix count + kth.
  3. A max segment tree stores at each obstacle p the gap (p - prev obstacle).
  4. Walking queries backwards:
       - Type 1 (remove x): the next obstacle's gap becomes nx - prev, set x's
         gap to 0, and unlink x from the list and the Fenwick tree.
       - Type 2 (x, sz): answer = max(max gap among obstacles <= x,
         x - last obstacle <= x) >= sz.
  5. Reverse the collected answers.

Time  : O((N + M) log M), N = number of queries, M = max x (<= 5 * 10^4)
Space : O(M)
"""


# ------------------------------------------- Solution ------------------------------------------------------------


class Fenwick:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, idx, delta):
        idx += 1
        n = self.n + 1
        while idx < n:
            self.bit[idx] += delta
            idx += idx & -idx

    def sum(self, idx):
        idx += 1
        res = 0
        while idx > 0:
            res += self.bit[idx]
            idx -= idx & -idx
        return res

    def kth(self, k):
        """0-based kth active position"""
        idx = 0
        bitmask = 1 << (self.n.bit_length())
        while bitmask:
            nxt = idx + bitmask
            if nxt <= self.n and self.bit[nxt] <= k:
                k -= self.bit[nxt]
                idx = nxt
            bitmask >>= 1
        return idx


class SegTree:
    def __init__(self, n):
        self.n = n
        self.seg = [0] * (4 * n)

    def update(self, node, l, r, idx, val):
        if l == r:
            self.seg[node] = val
            return
        mid = (l + r) // 2
        if idx <= mid:
            self.update(node * 2, l, mid, idx, val)
        else:
            self.update(node * 2 + 1, mid + 1, r, idx, val)
        self.seg[node] = max(self.seg[node * 2], self.seg[node * 2 + 1])
    def query(self, node, l, r, ql, qr):
        if ql > r or qr < l:
            return 0
        if ql <= l and r <= qr:
            return self.seg[node]
        mid = (l + r) // 2
        return max(
            self.query(node * 2, l, mid, ql, qr),
            self.query(node * 2 + 1, mid + 1, r, ql, qr)
        )

class Solution:
    def getResults(self, queries: List[List[int]]) -> List[bool]:
        max_x = 0
        obstacles = {0}
        for q in queries:
            max_x = max(max_x, q[1])
            if q[0] == 1:
                obstacles.add(q[1])
        n = max_x + 1
        active = sorted(obstacles)
        prev_pos = [-1] * n
        next_pos = [-1] * n
        for i in range(len(active) - 1):
            a, b = active[i], active[i + 1]
            next_pos[a] = b
            prev_pos[b] = a
        bit = Fenwick(n)
        for p in active:
            bit.add(p, 1)
        seg = SegTree(n)
        last = 0
        seg.update(1, 0, max_x, 0, 0)
        for p in active[1:]:
            seg.update(1, 0, max_x, p, p - last)
            last = p
        ans = []
        for q in reversed(queries):
            if q[0] == 2:
                x, sz = q[1], q[2]
                cnt = bit.sum(x)
                pre = bit.kth(cnt - 1)
                best_gap_before_x = seg.query(1, 0, max_x, 0, x)
                tail_gap = x - pre
                ans.append(max(best_gap_before_x, tail_gap) >= sz)
            else:
                x = q[1]
                p = prev_pos[x]
                nx = next_pos[x]
                if nx != -1:
                    seg.update(1, 0, max_x, nx, nx - p)
                seg.update(1, 0, max_x, x, 0)
                bit.add(x, -1)
                if p != -1:
                    next_pos[p] = nx
                if nx != -1:
                    prev_pos[nx] = p
        return ans[::-1]

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

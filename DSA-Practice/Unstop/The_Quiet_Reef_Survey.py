"""
Problem   : The Quiet Reef Survey
Platform  : Unstop 
Link      : https://unstop.com/code/practice/674481
Date      : 2026-11-28
Difficulty: Hard
Topics    : Segment Tree, Lazy Propagation, Monotonic Stack, Prefix Sum, Range Updates

Approach:
    Choose a contiguous segment of length <= cap that maximizes
    sum(gain) - pen * (max(rough) - min(rough)), and report its 1-indexed bounds.

    Sweep the right endpoint `cur`. For each candidate left endpoint l, keep
        val[l] = -pref[l] - pen * (max(rough[l..cur]) - min(rough[l..cur]))
    in a max segment tree, so the best score ending at cur is pref[cur+1] + max(val).
      - Two monotonic stacks (max and min) track the ranges where each rough
        value is the current max or min. When a stack pops, the range of left
        endpoints it covered gets a range update of -pen * (change in max/min).
      - Leaves start inactive at -HUGE, are activated when cur reaches them,
        and are deactivated by -HUGE once they fall outside the cap window.
      - The tree is non-propagating lazy: each node stores a pending add
        that is applied on the way back up.
      - Descending from the root toward the larger child recovers the best l.

Time  : O(n log n)  (each index is pushed and popped at most once per stack,
                     so there are O(n) range updates at O(log n) each)
Space : O(n)
"""


# ------------------------------------------------ Solution -------------------------------------------------------------


import sys

def main():
    raw = sys.stdin.buffer.read().split()
    cnt, cap, pen = int(raw[0]), int(raw[1]), int(raw[2])
    gain = [int(x) for x in raw[3::2][:cnt]]
    rough = [int(x) for x in raw[4::2][:cnt]]
    pref = [0] * (cnt + 1)
    for k in range(cnt):
        pref[k + 1] = pref[k] + gain[k]
    HUGE = 4 * 10 ** 18
    width = 1
    while width < cnt:
        width <<= 1
    val = [-HUGE] * (2 * width)
    pend = [0] * (2 * width)

    def bump(lo, hi, delta):
        lo += width
        hi += width
        a = lo >> 1
        b = (hi - 1) >> 1
        while lo < hi:
            if lo & 1:
                val[lo] += delta
                pend[lo] += delta
                lo += 1
            if hi & 1:
                hi -= 1
                val[hi] += delta
                pend[hi] += delta
            lo >>= 1
            hi >>= 1
        while a:
            x = val[2 * a]
            y = val[2 * a + 1]
            val[a] = (x if x > y else y) + pend[a]
            a >>= 1
        while b:
            x = val[2 * b]
            y = val[2 * b + 1]
            val[b] = (x if x > y else y) + pend[b]
            b >>= 1

    hs = []
    ls = []
    bs = None
    bf = bl = 0
    for cur in range(cnt):
        ct = rough[cur]
        bump(cur, cur + 1, HUGE - pref[cur])
        if pen:
            while hs and rough[hs[-1]] < ct:
                top = hs.pop()
                bef = hs[-1] if hs else -1
                bump(bef + 1, top + 1, -pen * (ct - rough[top]))
            hs.append(cur)
            while ls and rough[ls[-1]] > ct:
                top = ls.pop()
                bef = ls[-1] if ls else -1
                bump(bef + 1, top + 1, -pen * (rough[top] - ct))
            ls.append(cur)
        gone = cur - cap
        if gone >= 0:
            bump(gone, gone + 1, -HUGE)
        node = 1
        while node < width:
            node = 2 * node if val[2 * node] >= val[2 * node + 1] else 2 * node + 1
        total = pref[cur + 1] + val[1]
        if bs is None or total > bs:
            bs = total
            bf = node - width + 1
            bl = cur + 1
    print(bs)
    print(bf, bl)

main()

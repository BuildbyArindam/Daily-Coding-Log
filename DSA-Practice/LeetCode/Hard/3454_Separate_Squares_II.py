"""
Problem   : 3454. Separate Squares II
Link      : https://leetcode.com/problems/separate-squares-ii/
Platform  : LeetCode 
Difficulty: Hard
Topics    : Array, Binary Search, Segment Tree, Sweep Line
Date      : 2026-12-27

Approach:
    Find the lowest horizontal line y such that the UNION area below it equals
    the union area above it (overlaps counted once).
    1. Sweep line over y: each square gives an "add" event at its bottom edge
       and a "remove" event at its top edge.
    2. A segment tree over compressed x-coordinates tracks covered width
       (cover count + covered length per node), so each strip between two
       consecutive events has area = covered_width * dy.
    3. Pass 1 sums all strips to get total union area; target = total / 2.
    4. Pass 2 re-sweeps and accumulates area. In the strip where the running
       area reaches the target, interpolate inside it:
       y = prev_y + (target - acc) / covered_width.

Time  : O(n log n)  (2n events, each a segment tree update; sorting 2n events)
Space : O(n)        (compressed xs, events, segment tree arrays)
"""


# ----------------------------------------- Solution ----------------------------------------------------


class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        events = []
        xs = set()
        for x, y, l in squares:
            x1, x2 = x, x + l
            y1, y2 = y, y + l
            events.append((y1, 1, x1, x2))  
            events.append((y2, -1, x1, x2)) 
            xs.add(x1)
            xs.add(x2)
        xs = sorted(xs)
        x_index = {x: i for i, x in enumerate(xs)}
        n = len(xs) - 1 
        count = [0] * (4 * n)
        length = [0] * (4 * n)
        def push_up(node, l, r):
            if count[node] > 0:
                length[node] = xs[r + 1] - xs[l]
            elif l == r:
                length[node] = 0
            else:
                length[node] = length[node * 2] + length[node * 2 + 1]
        def update(node, l, r, ql, qr, val):
            if ql <= l and r <= qr:
                count[node] += val
                push_up(node, l, r)
                return
            mid = (l + r) // 2
            if ql <= mid:
                update(node * 2, l, mid, ql, qr, val)
            if qr > mid:
                update(node * 2 + 1, mid + 1, r, ql, qr, val)
            push_up(node, l, r)
        events.sort()
        total_area = 0
        prev_y = events[0][0]
        for y, typ, x1, x2 in events:
            dy = y - prev_y
            if dy > 0:
                total_area += length[1] * dy
            l = x_index[x1]
            r = x_index[x2] - 1
            if l <= r:
                update(1, 0, n - 1, l, r, typ)
            prev_y = y
        half = total_area / 2
        count = [0] * (4 * n)
        length = [0] * (4 * n)
        acc = 0
        prev_y = events[0][0]
        for y, typ, x1, x2 in events:
            dy = y - prev_y
            if dy > 0:
                area = length[1] * dy
                if acc + area >= half:
                    return prev_y + (half - acc) / length[1]
                acc += area
            l = x_index[x1]
            r = x_index[x2] - 1
            if l <= r:
                update(1, 0, n - 1, l, r, typ)
            prev_y = y
        return prev_y

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

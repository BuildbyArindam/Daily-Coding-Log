"""
Problem   : Tolerance Notes at the Pathology Desk
Platform  : Unstop 
Link      : https://unstop.com/code/practice/677091
Date      : 2026-12-09
Difficulty: Medium
Topics    : Sorting, Coordinate Compression, Fenwick Tree, Binary Search

Approach:
    Place each record on a timeline by its index, then sweep left to right.
    For each score, count the earlier scores within [score - tol, score + tol].
    Compress the scores to ranks, and use a Fenwick tree over the ranks to
    count earlier scores in a range in O(log n). Bisect finds the rank
    boundaries of the tolerance window.
    Sum the counts to get the total comparable pairs (each pair is counted
    once, at its later element). Track the first position with the maximum
    count (strict '>') for the busiest batch.

Complexity:
    Time  : O(n log n)  (sort + n Fenwick queries/updates + n bisects)
    Space : O(n)        (timeline, compressed axis, Fenwick tree)
"""


# ------------------------------------------------- Solution -----------------------------------------------------------


import sys
from bisect import bisect_left as bl, bisect_right as br

class Fenwick:
    __slots__ = ("size", "cells")

    def __init__(self, size):
        self.size = size
        self.cells = [0] * (size + 1)

    def bump(self, pos):
        c, s = self.cells, self.size
        while pos <= s:
            c[pos] += 1
            pos += pos & -pos

    def upto(self, pos):
        c, t = self.cells, 0
        while pos > 0:
            t += c[pos]
            pos -= pos & -pos
        return t

def solve():
    tokens = sys.stdin.buffer.read().split()
    n, tol = int(tokens[0]), int(tokens[1])
    timeline = [0] * n
    for k in range(n):
        idx = int(tokens[2 + 2 * k])
        timeline[idx - 1] = int(tokens[3 + 2 * k])
    axis = sorted(set(timeline))
    tree = Fenwick(len(axis))
    grand = 0
    top_cnt = -1
    top_id = 0
    for pos, sc in enumerate(timeline, 1):
        left = bl(axis, sc - tol)
        right = br(axis, sc + tol)
        found = tree.upto(right) - tree.upto(left)
        grand += found
        if found > top_cnt:
            top_cnt, top_id = found, pos
        tree.bump(bl(axis, sc) + 1)
    sys.stdout.write("Comparable pairs: %d\n" % grand)
    sys.stdout.write("Busiest batch: %d, earlier partners: %d\n" % (top_id, top_cnt))

solve()

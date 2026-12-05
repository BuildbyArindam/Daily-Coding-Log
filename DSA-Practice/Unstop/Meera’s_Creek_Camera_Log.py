"""
Problem   : Meera's Creek Camera Log
Platform  : Unstop 
Link      : https://unstop.com/code/practice/676292
Date      : 2026-12-05
Difficulty: Easy
Topics    : Array, Hashing, Frequency Counting, Binary Search

Approach  :
  Map each ID `s` to a sorted list of its timestamps. For entry i with
  timestamp t, binary search (bisect_left) for t - w in that list. The
  count of earlier entries in the window is len(lst) - idx. Then insort t
  to keep the list sorted. Track the max count and the first index where
  it occurs (strict `>` keeps the earliest).

Time      : O(n log n) for the searches, plus the insort shifts
            (O(k) per insert worst case, but a fast memmove; in-order
            timestamps make it O(1) amortized).
Space     : O(n)
"""


# -------------------------------------------------- Solution --------------------------------------------------------


import sys
from bisect import bisect_left, insort

def main():
    data = sys.stdin.buffer.read().split()
    n, w = int(data[0]), int(data[1])
    seen = {}
    res = []
    best, best_idx = -1, 0
    p = 2
    for i in range(1, n + 1):
        t = int(data[p]); s = int(data[p + 1]); p += 2
        lst = seen.get(s)
        if lst is None:
            seen[s] = [t]
            c = 0
        else:
            c = len(lst) - bisect_left(lst, t - w)
            insort(lst, t)
        res.append(c)
        if c > best:
            best, best_idx = c, i
    sys.stdout.write(" ".join(map(str, res)) + "\n" + "%d %d\n" % (best, best_idx))

main()

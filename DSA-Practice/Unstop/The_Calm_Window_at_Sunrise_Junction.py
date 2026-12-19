"""
Problem   : The Calm Window at Sunrise Junction
Platform  : Unstop
Link      : https://unstop.com/code/practice/679999
Difficulty: Easy
Date      : 2026-12-19
Topics    : Array, Sliding Window, Two Pointers, Monotonic Queue, Hashing

Approach:
    Find the longest contiguous window that satisfies both:
      (a) at most k distinct kinds, and
      (b) max(load) - min(load) <= d.
    A two-pointer sliding window expands `end` one step at a time.
      - A hash map counts kinds in the window, with a running distinct count.
      - Two monotonic deques hold indices of the window's max (decreasing)
        and min (increasing) loads, so both are read in O(1).
      - While either condition is violated, advance `start`, update the
        counts, and pop deque fronts that have left the window.
    The longest window is tracked with a strict `>` comparison, so ties
    keep the earliest window. Output is length, 1-indexed start, 1-indexed end.

Complexity:
    Time : O(n)  - each index enters and leaves each deque at most once,
                   and `start` and `end` each move forward at most n times.
    Space: O(n)  - the deques and the kinds hash map in the worst case.
"""


# ------------------------------------------------ Solution -------------------------------------------------------


import sys
from collections import deque

def solve():
    tokens = sys.stdin.buffer.read().split()
    n, k, d = int(tokens[0]), int(tokens[1]), int(tokens[2])
    kinds = tokens[3:3 + n]
    loads = list(map(int, tokens[3 + n:3 + 2 * n]))
    seen = {}
    distinct = 0
    big = deque()
    small = deque()
    start = 0
    top_len, top_from = 0, 0
    for end in range(n):
        v = loads[end]
        while small and loads[small[-1]] >= v:
            small.pop()
        small.append(end)
        while big and loads[big[-1]] <= v:
            big.pop()
        big.append(end)
        c = kinds[end]
        cnt = seen.get(c, 0)
        if cnt == 0:
            distinct += 1
        seen[c] = cnt + 1
        while distinct > k or loads[big[0]] - loads[small[0]] > d:
            g = kinds[start]
            seen[g] -= 1
            if seen[g] == 0:
                distinct -= 1
            start += 1
            if big[0] < start:
                big.popleft()
            if small[0] < start:
                small.popleft()
        span = end - start + 1
        if span > top_len:
            top_len = span
            top_from = start
    sys.stdout.write("%d %d %d\n" % (top_len, top_from + 1, top_from + top_len))

solve()

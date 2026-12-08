"""
Problem   : Quiet Rows of the Glasshouse
Platform  : Unstop
Link      : https://unstop.com/code/practice/677022
Difficulty: Easy
Date      : 2026-12-08
Topics    : Array, Sliding Window, Two Pointers, Monotonic Queue, Frequency Counting

Approach:
    Variable-size sliding window over [start, end]. For each new end:
      - Two monotonic deques track the window's max and min level in O(1).
      - A frequency map tracks distinct kinds in the window.
    While (max - min > tol) or (distinct kinds > cap), shrink from the left,
    updating the frequency map and popping deque fronts that fall outside the window.
    Record the longest valid window, keeping the earliest one on ties.

Complexity:
    Time : O(n), each index is pushed/popped from each deque at most once,
           and `start` only moves forward.
    Space: O(n) worst case for the deques and frequency map.
"""


# --------------------------------------------------- Solution -------------------------------------------------------------


import sys
from collections import deque

def main():
    raw = sys.stdin.buffer.read().split()
    n = int(raw[0])
    tol = int(raw[1])
    cap = int(raw[2])
    level = [int(x) for x in raw[3:3 + 2 * n:2]]
    kind = [int(x) for x in raw[4:4 + 2 * n:2]]
    hi = deque()   
    lo = deque()   
    seen = {}
    distinct = 0
    start = 0
    best_len = 0
    best_start = 0
    for end in range(n):
        v = level[end]
        while hi and level[hi[-1]] <= v:
            hi.pop()
        hi.append(end)
        while lo and level[lo[-1]] >= v:
            lo.pop()
        lo.append(end)
        c = kind[end]
        prev = seen.get(c, 0)
        if prev == 0:
            distinct += 1
        seen[c] = prev + 1
        while level[hi[0]] - level[lo[0]] > tol or distinct > cap:
            c0 = kind[start]
            seen[c0] -= 1
            if seen[c0] == 0:
                distinct -= 1
            start += 1
            if hi[0] < start:
                hi.popleft()
            if lo[0] < start:
                lo.popleft()

        span = end - start + 1
        if span > best_len:
            best_len = span
            best_start = start
    sys.stdout.write(
        "Longest stretch: %d days, from day %d to day %d\n"
        % (best_len, best_start + 1, best_start + best_len)
    )

main()

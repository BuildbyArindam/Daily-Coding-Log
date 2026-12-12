
Camera trap season study
 · PY
"""
Problem    : Camera Trap Season Study
Platform   : Unstop
Link       : https://unstop.com/code/practice/677593
Difficulty : Easy
Topics     : Array, Sliding Window, Two Pointers, Monotonic Queue
Date       : 2026-12-12
 
Approach:
    Find the longest contiguous window where
      1. no kind appears more than `cap` times, and
      2. max(mass) - min(mass) <= `lim`.
    Extend the right end one element at a time. A frequency array tracks
    kind counts, and two monotonic deques of indices track the window's
    maximum and minimum mass. While either condition fails, advance the
    left end and drop indices that fall out of the window.
    Output the best length and its 1-based start. The strict `>` update
    keeps the earliest window on ties.
 
Time Complexity  : O(n) amortized (each index enters and leaves each deque
                   at most once)
Space Complexity : O(n + K), where K is the size of the frequency array
"""


# ----------------------------------------------- Solution -----------------------------------------------------------------


import sys
from collections import deque

def solve():
    raw = sys.stdin.buffer.read().split()
    n, lim, cap = int(raw[0]), int(raw[1]), int(raw[2])
    kinds = raw[3::2][:n]
    mass = raw[4::2][:n]
    kinds = list(map(int, kinds))
    mass = list(map(int, mass))
    seen = [0] * (100002)
    hi_q = deque()  
    lo_q = deque()  
    best_len = 0
    best_begin = 1
    begin = 0
    for end in range(n):
        cur = mass[end]
        while hi_q and mass[hi_q[-1]] <= cur:
            hi_q.pop()
        hi_q.append(end)
        while lo_q and mass[lo_q[-1]] >= cur:
            lo_q.pop()
        lo_q.append(end)
        seen[kinds[end]] += 1
        while seen[kinds[end]] > cap or mass[hi_q[0]] - mass[lo_q[0]] > lim:
            seen[kinds[begin]] -= 1
            begin += 1
            if hi_q[0] < begin:
                hi_q.popleft()
            if lo_q[0] < begin:
                lo_q.popleft()
        span = end - begin + 1
        if span > best_len:
            best_len = span
            best_begin = begin + 1
    sys.stdout.write(str(best_len) + " " + str(best_begin) + "\n")

solve()

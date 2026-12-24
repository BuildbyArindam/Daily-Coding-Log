"""
Problem   : Abyssal Cable Survey
Platform  : Unstop
Link      : https://unstop.com/code/practice/682534
Difficulty: Medium
Topics    : Array, Sliding Window, Two Pointers, Monotonic Queue
Date      : 2026-12-24

Approach:
    Find the longest contiguous window where
      (a) distinct species <= max_species, and
      (b) max(depth) - min(depth) <= max_gap.
    Expand the right end one step at a time. Keep a species frequency array
    for the distinct count, plus two monotonic deques (decreasing for the
    window max, increasing for the window min). While either constraint is
    violated, advance the left end and drop expired indices from the deque
    fronts. Track the longest window, keeping the earliest start on ties
    (strict '>'). Output: length and 1-indexed start.

Complexity:
    Time  : O(N), each index enters and leaves each deque at most once
    Space : O(N + S), where S = 200002 is the species-count array size
"""


# -------------------------------------------------- Solution --------------------------------------------------------------


import sys
from collections import deque

def solve():
    raw = sys.stdin.buffer.read().split()
    total, max_species, max_gap = int(raw[0]), int(raw[1]), int(raw[2])
    depth_log = list(map(int, raw[3:3 + 2 * total:2]))
    code_log = list(map(int, raw[4:4 + 2 * total:2]))
    seen_count = [0] * 200002
    kinds = 0
    peak_q = deque()   
    floor_q = deque() 
    best_len = 0
    best_start = 0
    tail = 0
    for head in range(total):
        cur = depth_log[head]
        while peak_q and depth_log[peak_q[-1]] <= cur:
            peak_q.pop()
        peak_q.append(head)
        while floor_q and depth_log[floor_q[-1]] >= cur:
            floor_q.pop()
        floor_q.append(head)
        sp = code_log[head]
        if seen_count[sp] == 0:
            kinds += 1
        seen_count[sp] += 1
        while kinds > max_species or depth_log[peak_q[0]] - depth_log[floor_q[0]] > max_gap:
            out_sp = code_log[tail]
            seen_count[out_sp] -= 1
            if seen_count[out_sp] == 0:
                kinds -= 1
            tail += 1
            if peak_q[0] < tail:
                peak_q.popleft()
            if floor_q[0] < tail:
                floor_q.popleft()
        span = head - tail + 1
        if span > best_len:    
            best_len = span
            best_start = tail
    sys.stdout.write(str(best_len) + " " + str(best_start + 1) + "\n")

solve()

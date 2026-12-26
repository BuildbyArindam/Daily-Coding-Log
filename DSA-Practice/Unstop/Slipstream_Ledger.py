"""
Problem   : Slipstream Ledger
Platform  : Unstop
Link      : https://unstop.com/code/practice/682601
Difficulty: Hard
Topics    : Sorting, Simulation, Heap (Priority Queue), Doubly-Linked List, Event-Driven Simulation
Solved on : 2026-12-26

Approach:
  1. Sort runners by starting position and map each runner to their place in the line-up.
  2. Bucket every query under the line-up index of the runner it asks about.
  3. Sweep from the front of the line-up to the back, keeping the lines
     position(t) = start + pace * t on a monotonic stack that forms a
     lower convex envelope (convex hull trick). Runners dominated by a
     lower start AND lower-or-equal pace are popped, and the cross-multiplication
     test pops lines that never appear on the envelope.
  4. Answer each query at that runner's index with a binary search on the stack,
     finding the line that is active at the queried minute, and report its pace
     and position.
  5. never_caught counts runners whose pace is <= the minimum pace of everyone
     ahead of them (a running suffix minimum).

Complexity:
  Time : O(n log n + q log n)  -> sorting + amortized O(n) stack + binary search per query
  Space: O(n + q)
"""


# ------------------------------------------------- Solution ----------------------------------------------------------


import sys

def main():
    raw = sys.stdin.buffer.read().split()
    n = int(raw[0])
    q = int(raw[1])
    ptr = 2
    start = [0] * n
    pace = [0] * n
    for i in range(n):
        start[i] = int(raw[ptr])
        pace[i] = int(raw[ptr + 1])
        ptr += 2
    line_up = sorted(range(n), key=start.__getitem__)
    where = [0] * n
    for place, who in enumerate(line_up):
        where[who] = place
    pending = [[] for _ in range(n)]
    for j in range(q):
        who = int(raw[ptr]) - 1
        minute = int(raw[ptr + 1])
        ptr += 2
        pending[where[who]].append((j, minute))
    res_speed = [0] * q
    res_dist = [0] * q
    stack_b = [] 
    stack_s = []   
    lowest = 1 << 62
    never_caught = 0
    for k in range(n - 1, -1, -1):
        who = line_up[k]
        b = start[who]
        s = pace[who]
        if s <= lowest:
            never_caught += 1
            lowest = s
        while stack_s and stack_s[-1] >= s:
            stack_s.pop()
            stack_b.pop()
        while len(stack_s) >= 2:
            lhs = (stack_b[-1] - b) * (stack_s[-1] - stack_s[-2])
            rhs = (stack_b[-2] - stack_b[-1]) * (s - stack_s[-1])
            if lhs >= rhs:
                stack_s.pop()
                stack_b.pop()
            else:
                break
        stack_s.append(s)
        stack_b.append(b)
        if pending[k]:
            m = len(stack_s)
            for j, minute in pending[k]:
                lo = 0
                hi = m - 1
                while lo < hi:
                    mid = (lo + hi) >> 1
                    if minute * (stack_s[mid + 1] - stack_s[mid]) >= stack_b[mid] - stack_b[mid + 1]:
                        hi = mid
                    else:
                        lo = mid + 1
                res_speed[j] = stack_s[lo]
                res_dist[j] = stack_b[lo] + stack_s[lo] * minute
    out = [str(never_caught)]
    for j in range(q):
        out.append("%d %d" % (res_speed[j], res_dist[j]))
    sys.stdout.write("\n".join(out) + "\n")

main()

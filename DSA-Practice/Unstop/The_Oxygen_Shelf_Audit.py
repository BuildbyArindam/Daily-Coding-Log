"""
Problem   : The Oxygen Shelf Audit
Platform  : Unstop
Link      : https://unstop.com/code/practice/674995
Difficulty: Medium
Topics    : Heap (Priority Queue), Hashing, Simulation, Data Structures
Date      : 2026-11-29

Approach:
    Simulate the shelf with two structures:
      - `shelf`: dict {serial -> current expiry}, the source of truth.
      - `queue`: min-heap of (expiry, serial), ordered by earliest expiry.
    Updates (REFILL, REMOVE, re-ADD) never edit the heap. Instead, they
    change `shelf`, and stale heap entries are discarded lazily.
    On ISSUE, pop from the heap until the top is valid:
      - stale (shelf[ser] != exp) -> discard
      - expired (exp < day)       -> discard
      - otherwise                 -> issue it, remove from shelf
    If the heap empties, output NONE. A final line reports TOTAL issued.

Complexity:
    Time : O(N log N). Each entry is pushed once and popped at most once,
           and each heap operation costs O(log N).
    Space: O(N) for the dict, the heap and the report.
"""


# --------------------------------------------------- Solution ------------------------------------------------------


import sys
import heapq

def run_audit():
    stream = sys.stdin.buffer.read().split(b"\n")
    total_entries = int(stream[0])
    shelf = {}
    queue = []
    report = []
    handed = 0
    push = heapq.heappush
    pop = heapq.heappop
    for idx in range(1, total_entries + 1):
        parts = stream[idx].split()
        day = int(parts[0])
        cmd = parts[1]
        if cmd == b"ISSUE":
            chosen = None
            while queue:
                exp, ser = queue[0]
                if shelf.get(ser) != exp:
                    pop(queue)
                    continue
                if exp < day:
                    pop(queue)
                    continue
                chosen = ser
                pop(queue)
                break
            if chosen is None:
                report.append("%d NONE" % day)
            else:
                del shelf[chosen]
                handed += 1
                report.append("%d %d" % (day, chosen))
        elif cmd == b"ADD":
            ser = int(parts[2])
            exp = int(parts[3])
            shelf[ser] = exp
            push(queue, (exp, ser))
        elif cmd == b"REFILL":
            ser = int(parts[2])
            exp = int(parts[3])
            cur = shelf.get(ser)
            if cur is not None and cur >= day:
                shelf[ser] = exp
                push(queue, (exp, ser))
        else:  
            ser = int(parts[2])
            if ser in shelf:
                del shelf[ser]
    report.append("TOTAL %d" % handed)
    sys.stdout.write("\n".join(report) + "\n")

run_audit()

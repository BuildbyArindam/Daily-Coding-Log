"""
Problem   : Last Drops Over Harbour Field
Platform  : Unstop
Link      : https://unstop.com/code/practice/676955
Difficulty: Easy
Date      : 2026-12-07
Topics    : Heap (Priority Queue), Hashing, Lazy Deletion, Simulation

Approach
--------
Maintain a min-heap of (fuel, registration) plus a dict `fuel_of` holding the
current fuel level of each plane still in the queue.
- Add plane / REFUEL: update `fuel_of` and push the new (fuel, reg) entry.
  Old heap entries are not removed; they just become stale.
- DIVERT: delete the plane from `fuel_of` (lazy deletion).
- LAND: pop from the heap until an entry matches `fuel_of[reg]`. That entry is
  the plane with the lowest fuel, so it lands and is removed. If the heap
  empties, output NONE.

Complexity
----------
Time  : O(Q log Q). Each command pushes at most one heap entry, and each entry
        is popped at most once (amortized lazy deletion).
Space : O(Q) for the heap and the dict.
"""


# -------------------------------------------------- Solution --------------------------------------------------------------


import sys
import heapq

def main():
    raw = sys.stdin.buffer.read().split()
    q = int(raw[0])
    cursor = 1
    fuel_of = {}      
    heap = []     
    report = []
    push = heapq.heappush
    pop = heapq.heappop
    for _ in range(q):
        cmd = raw[cursor]
        cursor += 1
        if cmd == b'LAND':
            cleared = None
            while heap:
                fl, reg = pop(heap)
                if fuel_of.get(reg) == fl:
                    cleared = (reg, fl)
                    break
            if cleared is None:
                report.append("NONE")
            else:
                del fuel_of[cleared[0]]
                report.append("%d %d" % cleared)
        elif cmd == b'DIVERT':
            reg = int(raw[cursor])
            cursor += 1
            fuel_of.pop(reg, None)
        elif cmd == b'REFUEL':
            reg = int(raw[cursor])
            extra = int(raw[cursor + 1])
            cursor += 2
            new_level = fuel_of[reg] + extra
            fuel_of[reg] = new_level
            push(heap, (new_level, reg))
        else: 
            reg = int(raw[cursor])
            lvl = int(raw[cursor + 1])
            cursor += 2
            fuel_of[reg] = lvl
            push(heap, (lvl, reg))
    sys.stdout.write("\n".join(report) + ("\n" if report else ""))

main()

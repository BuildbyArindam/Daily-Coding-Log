"""
Problem   : Cold Store Dispensing Ledger
Platform  : Unstop 
Link      : https://unstop.com/code/practice/677828
Date      : 2026-12-15
Difficulty: Medium
Topics    : Heap (Priority Queue), Greedy, Array, Data Structures

Approach:
    Keep one min-heap of batches per drug, ordered by (expiry day, arrival no.).
    - Restock (R): push [expiry, arrival_no, qty] onto that drug's heap.
    - Dispense (D): first pop and count as waste every batch that expired
      before the current day. Then greedily consume from the earliest-expiring
      batches (FEFO). A partly used batch is updated in place; its key is
      unchanged, so the heap stays valid.
      Output "FULL <batches used>" or "SHORT <unfilled qty>".
    - At the end, add the quantity of all batches that expired before the
      final event day to the waste total and print "WASTE <total>".

Complexity (N = number of events):
    Time  : O(N log N). Each batch is pushed once and popped at most once.
            A partial consume is O(1).
    Space : O(N) for the heaps.
"""


# ------------------------------------------------- Solution -----------------------------------------------------------


import sys
from heapq import heappush as hp_in, heappop as hp_out

def run_pharmacy():
    tokens = sys.stdin.read().split()
    total_entries = int(tokens[0])
    cursor = 1
    shelves = {}        
    discarded = 0     
    reports = []
    arrival_no = 0
    final_day = 0
    for _ in range(total_entries):
        kind = tokens[cursor]
        final_day = int(tokens[cursor + 1])
        drug = int(tokens[cursor + 2])
        if kind == 'R':
            qty = int(tokens[cursor + 3])
            last_ok = int(tokens[cursor + 4])
            cursor += 5
            arrival_no += 1
            if drug not in shelves:
                shelves[drug] = []
            hp_in(shelves[drug], [last_ok, arrival_no, qty])
        else:
            want = int(tokens[cursor + 3])
            cursor += 4
            pile = shelves.get(drug)
            used_batches = 0
            if pile:
                while pile and pile[0][0] < final_day:
                    discarded += hp_out(pile)[2]
                while want > 0 and pile:
                    top = pile[0]
                    if top[2] <= want:
                        want -= top[2]
                        used_batches += 1
                        hp_out(pile)
                    else:
                        top[2] -= want
                        want = 0
                        used_batches += 1
            if want > 0:
                reports.append("SHORT " + str(want))
            else:
                reports.append("FULL " + str(used_batches))
    for pile in shelves.values():
        for item in pile:
            if item[0] < final_day:
                discarded += item[2]
    reports.append("WASTE " + str(discarded))
    sys.stdout.write("\n".join(reports) + "\n")

run_pharmacy()

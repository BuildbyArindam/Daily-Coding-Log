"""
Problem   : Expiry Ledger at Harbourview
Platform  : Unstop 
Link      : https://unstop.com/code/practice/675393
Date      : 2026-12-04
Difficulty: Medium
Topics    : Heap (Priority Queue), Greedy, Hashing, Simulation

Approach
--------
Keep a hash map: medicine id -> min-heap of [expiry, quantity] batches.
- Stock event (S): push the batch onto that medicine's heap.
- Dispense event: first pop batches whose expiry < current time (expired),
  then greedily consume from the earliest-expiring batch (FEFO). If a batch
  is only partly used, reduce its quantity in place; otherwise pop it.
  Output "<fulfilled> <unfulfilled>".
The in-place decrement is safe: the top has the smallest expiry, and lowering
its quantity cannot break the heap order.

Complexity
----------
Time  : O(N log N). Each batch is pushed once and popped at most once, so
        pops are amortized across all queries.
Space : O(N) for the batches stored across all heaps.
"""


# --------------------------------------------------- Solution ---------------------------------------------------------


import sys
from heapq import heappush, heappop

def run():
    raw = sys.stdin.buffer.read().split()
    total = int(raw[0])
    cursor = 1
    stock = {}      
    answers = []
    for _ in range(total):
        kind = raw[cursor]
        when = int(raw[cursor + 1])
        med = int(raw[cursor + 2])
        qty = int(raw[cursor + 3])
        if kind == b'S':
            exp = int(raw[cursor + 4])
            cursor += 5
            bucket = stock.get(med)
            if bucket is None:
                bucket = stock[med] = []
            heappush(bucket, [exp, qty])
        else:
            cursor += 4
            bucket = stock.get(med)
            wanted = qty
            if bucket:
                while bucket and bucket[0][0] < when:
                    heappop(bucket)
                while wanted and bucket:
                    top = bucket[0]
                    if top[1] > wanted:
                        top[1] -= wanted      
                        wanted = 0
                    else:
                        wanted -= top[1]
                        heappop(bucket)
            answers.append("%d %d" % (qty - wanted, wanted))
    sys.stdout.write("\n".join(answers) + "\n")

run()

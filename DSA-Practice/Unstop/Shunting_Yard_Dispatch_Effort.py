"""
Problem    : Shunting Yard Dispatch Effort
Platform   : Unstop
Link       : https://unstop.com/code/practice/677660
Difficulty : Easy
Topics     : Fenwick Tree (BIT), Stack, Array, Hashing
Date       : 2026-12-13
 
Approach
--------
- Give every "IN" event an increasing slot number and mark that slot
  as occupied in a Fenwick tree.
- Keep a hash map from cargo type to a stack of its occupied slots, so
  "OUT" picks the most recently arrived wagon of that cargo.
- The answer for "OUT" is the number of wagons standing after that slot:
  standing - prefix_sum(slot). Then remove the slot from the tree.
- If no wagon of that cargo is standing, report "MISSING".
 
Complexity (N = number of events)
---------------------------------
Time  : O(N log N)
Space : O(N)
"""


# ----------------------------------------------- Solution ---------------------------------------------------------


import sys

def solve():
    tokens = sys.stdin.buffer.read().split()
    total_events = int(tokens[0])
    fen = [0] * (total_events + 2)
    limit = total_events + 1
    lanes = {}
    report = []
    slot_counter = 0
    standing = 0  
    pos = 1
    for _ in range(total_events):
        action = tokens[pos]
        cargo = int(tokens[pos + 1])
        pos += 2

        if action == b"IN":
            slot_counter += 1
            standing += 1
            i = slot_counter
            while i <= limit:
                fen[i] += 1
                i += i & (-i)
            if cargo in lanes:
                lanes[cargo].append(slot_counter)
            else:
                lanes[cargo] = [slot_counter]
        else:
            lane = lanes.get(cargo)
            if not lane:
                report.append("MISSING")
                continue
            target = lane.pop()
            upto = 0
            j = target
            while j > 0:
                upto += fen[j]
                j -= j & (-j)
            report.append(str(standing - upto))
            j = target
            while j <= limit:
                fen[j] -= 1
                j += j & (-j)
            standing -= 1
    sys.stdout.write("\n".join(report))
    if report:
        sys.stdout.write("\n")

solve()

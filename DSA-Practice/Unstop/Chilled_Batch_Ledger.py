"""
Problem   : Chilled Batch Ledger
Platform  : Unstop
Link      : https://unstop.com/code/practice/682266
Difficulty: Easy
Topics    : Heap (Priority Queue), Hashing, Simulation, Greedy
Date      : 2026-12-31

Approach:
    Process the queries in order. Each added batch gets a unique sequence
    number, and its remaining count is stored in left[seq]. A min-heap keyed
    on (expiry, batch_id, seq) always exposes the batch that expires first,
    which is the greedy choice for serving a request.

    - A (add)    : push the batch onto the heap and register its seq under
                   its id in a hash map.
    - R (remove) : look up every seq for that id and zero its count. The
                   heap entries are deleted lazily.
    - Request    : while demand remains, look at the heap top. Pop it if it
                   is expired (exp < day) or empty. Otherwise take
                   min(need, left) from it and record its id as the last
                   batch used. Print units given and the last batch id
                   (-1 if nothing was served).

Complexity:
    Time  : O(Q log Q). Each batch is pushed once and popped at most once,
            and every other step is O(1). Each R scans the seqs registered
            under that id, which is cheap unless the same id is added and
            removed many times.
    Space : O(Q) for the heap, the counts array and the id map.
"""


# ------------------------------------------------- Solution ----------------------------------------------------------------


import sys
from heapq import heappush, heappop

def main():
    tok = sys.stdin.read().split()
    q = int(tok[0])
    p = 1
    left = []      
    by_id = {}    
    heap = []     
    out = []
    for _ in range(q):
        day = int(tok[p])
        t = tok[p + 1].upper()
        if t == 'A':
            bid = int(tok[p + 2])
            exp = int(tok[p + 3])
            cnt = int(tok[p + 4])
            p += 5
            seq = len(left)
            left.append(cnt)
            by_id.setdefault(bid, []).append(seq)
            heappush(heap, (exp, bid, seq))
        elif t == 'R':
            bid = int(tok[p + 2])
            p += 3
            for s in by_id.get(bid, ()):
                left[s] = 0
        else:
            need = int(tok[p + 2])
            p += 3
            given = 0
            who = -1
            while need > 0 and heap:
                exp, bid, s = heap[0]
                if exp < day or left[s] == 0:
                    heappop(heap)
                    continue
                use = min(need, left[s])
                left[s] -= use
                need -= use
                given += use
                who = bid
                if left[s] == 0:
                    heappop(heap)
            out.append(str(given) + " " + str(who))
    print("\n".join(out))

main()

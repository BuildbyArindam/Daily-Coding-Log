
"""
Problem    : Nearest Lifeboat Beacon
Platform   : Unstop 
Link       : https://unstop.com/code/practice/678063
Date       : 2026-12-14
Difficulty : Hard
Topics     : Tree, Centroid Decomposition, Priority Queue, Lazy Deletion
 
Approach
--------
1. Build a centroid decomposition of the weighted tree iteratively
   (no recursion limit issues). For every level, store each node's
   centroid ancestor and its distance to that centroid.
2. Each centroid keeps a min-heap of active nodes in its component,
   encoded as distance * (n + 1) + node, so the smallest key is the
   nearest node, with ties going to the smaller node id.
3. Toggle: flip the node's state. When turning it on, push it into the
   heaps of all its centroid ancestors. When turning it off, do nothing
   else (lazy deletion).
4. Query: for each centroid ancestor, pop inactive nodes off the top,
   then combine the top entry with the query node's distance to that
   centroid. Take the minimum, or print NONE if every heap is empty.
5. Finally, print the number of active nodes.
 
Complexity (n = nodes, q = queries)
-----------------------------------
Preprocessing : O(n log n)
Toggle        : O(log n * log(n + q)) to turn on, O(1) to turn off
Query         : O(log n), plus amortized cost of lazy pops
Overall time  : O((n + q) * log n * log(n + q))
Space         : O((n + q) * log n), including stale heap entries
"""


# ---------------------------------------------- Solution -------------------------------------------------------


import sys
from heapq import heapify, heappush, heappop

def main():
    tokens = sys.stdin.buffer.read().split()
    n = int(tokens[0])
    qn = int(tokens[1])
    bits = tokens[2]
    live = [False] * (n + 1)
    for i in range(n):
        live[i + 1] = (bits[i] == 49)
    nbr = [[] for _ in range(n + 1)]
    ptr = 3
    for _ in range(n - 1):
        a = int(tokens[ptr]); b = int(tokens[ptr + 1]); c = int(tokens[ptr + 2])
        ptr += 3
        nbr[a].append((b, c))
        nbr[b].append((a, c))
    K = n + 1                       
    layer_anc = []                  
    layer_d = []                  
    depth_of = [0] * (n + 1)     
    removed = [False] * (n + 1)
    pool = [None] * (n + 1)       
    prev = [0] * (n + 1)
    size = [0] * (n + 1)
    work = [(1, 0)]
    while work:
        root, lev = work.pop()
        comp = [root]
        prev[root] = 0
        idx = 0
        while idx < len(comp):
            x = comp[idx]
            idx += 1
            px = prev[x]
            for y, _w in nbr[x]:
                if y != px and not removed[y]:
                    prev[y] = x
                    comp.append(y)
        total = len(comp)
        for x in comp:
            size[x] = 1
        for x in reversed(comp):
            if prev[x]:
                size[prev[x]] += size[x]
        cen = root
        while True:
            move = 0
            for y, _w in nbr[cen]:
                if y != prev[cen] and not removed[y] and size[y] * 2 > total:
                    move = y
                    break
            if not move:
                break
            cen = move
        if lev == len(layer_anc):
            layer_anc.append([0] * (n + 1))
            layer_d.append([0] * (n + 1))
        LA = layer_anc[lev]
        LD = layer_d[lev]
        depth_of[cen] = lev
        LA[cen] = cen
        LD[cen] = 0
        bag = []
        if live[cen]:
            bag.append(cen)
        prev[cen] = 0
        queue = [cen]
        for x in queue:
            px = prev[x]
            dx = LD[x]
            for y, w in nbr[x]:
                if y != px and not removed[y]:
                    prev[y] = x
                    LD[y] = dx + w
                    LA[y] = cen
                    queue.append(y)
                    if live[y]:
                        bag.append((dx + w) * K + y)
        heapify(bag)
        pool[cen] = bag
        removed[cen] = True
        for y, _w in nbr[cen]:
            if not removed[y]:
                work.append((y, lev + 1))
    count_on = sum(1 for i in range(1, n + 1) if live[i])
    out = []
    pos = ptr
    BIG = float('inf')
    for _ in range(qn):
        kind = tokens[pos]
        v = int(tokens[pos + 1])
        pos += 2
        top = depth_of[v]
        if kind == b'T':
            if live[v]:
                live[v] = False
                count_on -= 1
            else:
                live[v] = True
                count_on += 1
                for l in range(top + 1):
                    heappush(pool[layer_anc[l][v]], layer_d[l][v] * K + v)
        else:
            best = BIG
            for l in range(top + 1):
                h = pool[layer_anc[l][v]]
                while h and not live[h[0] % K]:
                    heappop(h)
                if h:
                    cand = h[0] + layer_d[l][v] * K
                    if cand < best:
                        best = cand
            if best == BIG:
                out.append("NONE")
            else:
                d, who = divmod(best, K)
                out.append("%d %d" % (who, d))
    out.append("ACTIVE %d" % count_on)
    sys.stdout.write("\n".join(out) + "\n")

main()

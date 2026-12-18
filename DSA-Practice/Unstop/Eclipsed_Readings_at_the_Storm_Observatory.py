"""
Problem   : Eclipsed Readings at the Storm Observatory
Platform  : Unstop
Link      : https://unstop.com/code/practice/680033
Difficulty: Medium
Date      : 2026-12-18
Topics    : Coordinate Compression, Offline Processing, Sorting,
            2D Dominance, Fenwick Tree (BIT)

Approach:
    For each reading, count how many other readings have strictly higher
    heat AND strictly lower pressure (2D dominance count).
    1. Compress pressure values to ranks 1..m.
    2. Sort indices by heat in descending order and process them in
       groups of equal heat.
    3. For each group, first query the Fenwick tree for the number of
       inserted readings with pressure rank < current rank, then insert
       the whole group. Querying before inserting keeps ties in heat
       from counting each other.
    4. Print all counts, then the first reading with the maximum count.

Complexity:
    Time : O(N log N)  (sorting + N Fenwick updates/queries)
    Space: O(N)        (compression map, Fenwick tree, answer array)
"""


# ------------------------------------------------ Solution -----------------------------------------------------------------


import sys

def emit(counts, names):
    top = max(counts)
    pos = counts.index(top)       
    sys.stdout.write(" ".join(map(str, counts)) + "\n")
    sys.stdout.write("Most eclipsed: %s %d\n" % (names[pos], top))

def fenwick_add(fw, size, pos):
    while pos <= size:
        fw[pos] += 1
        pos += pos & (-pos)

def fenwick_sum(fw, pos):
    acc = 0
    while pos > 0:
        acc += fw[pos]
        pos &= pos - 1
    return acc

def solve():
    tokens = sys.stdin.buffer.read().split()
    total = int(tokens[0])
    end = 3 * total + 1
    names = [t.decode() for t in tokens[1:end:3]]
    heat = [int(t) for t in tokens[2:end:3]]
    pres = [int(t) for t in tokens[3:end:3]]
    ladder = {}
    for rank, val in enumerate(sorted(set(pres)), 1):
        ladder[val] = rank
    m = len(ladder)
    fw = [0] * (m + 1)
    answer = [0] * total
    seq = sorted(range(total), key=heat.__getitem__, reverse=True)
    lo = 0
    while lo < total:
        hi = lo
        cur = heat[seq[lo]]
        while hi < total and heat[seq[hi]] == cur:
            hi += 1
        for z in range(lo, hi):
            who = seq[z]
            answer[who] = fenwick_sum(fw, ladder[pres[who]] - 1)
        for z in range(lo, hi):
            fenwick_add(fw, m, ladder[pres[seq[z]]])
        lo = hi
    emit(answer, names)

solve()

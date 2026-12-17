"""
Problem    : The Glass Atrium Highlight Screen
Platform   : Unstop
Link       : https://unstop.com/code/practice/679966
Difficulty : Easy
Topics     : Heap (Priority Queue), Hash Table, Hashing, Simulation
Date       : 2026-12-17

Approach:
    - Keep each ID's current score in a hash map and removed IDs in a set.
    - On every score update, push (-score, id) into a min-heap, so the top
      is the highest score, with ties going to the smallest ID.
    - Removed IDs ignore all later updates.
    - On a query, lazily pop stale or removed entries until the top is valid.
      Print "id score", or "NONE" if the heap is empty.

Complexity (n = number of operations):
    Time  : O(n log n), as each entry is pushed and popped at most once
    Space : O(n) for the heap, hash map and set
"""


# ---------------------------------------------- Solution -------------------------------------------------------


import sys
from heapq import heappush as _hp, heappop as _hq

def _run():
    _tok = sys.stdin.read().split()
    _n = int(_tok[0])
    _pos = 1
    _score = {}
    _gone = set()
    _pq = []
    _res = []

    for _ in range(_n):
        _t = _tok[_pos]
        if _t == 'Q':
            _pos += 1
            while _pq:
                _neg, _id = _pq[0]
                if _id in _gone or _score.get(_id) != -_neg:
                    _hq(_pq)
                else:
                    break
            if _pq:
                _res.append("%d %d" % (_pq[0][1], -_pq[0][0]))
            else:
                _res.append("NONE")
        elif _t == 'R':
            _id = int(_tok[_pos + 1])
            _pos += 2
            _gone.add(_id)
            _score.pop(_id, None)
        else:
            _id = int(_tok[_pos + 1])
            _delta = int(_tok[_pos + 2])
            _pos += 3
            if _id in _gone:
                continue
            _cur = _score.get(_id, 0) + _delta
            _score[_id] = _cur
            _hp(_pq, (-_cur, _id))
    sys.stdout.write("\n".join(_res) + ("\n" if _res else ""))

_run()

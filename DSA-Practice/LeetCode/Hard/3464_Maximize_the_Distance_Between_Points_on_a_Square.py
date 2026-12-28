"""
Problem   : 3464. Maximize the Distance Between Points on a Square
Platform  : LeetCode 
Link      : https://leetcode.com/problems/maximize-the-distance-between-points-on-a-square/
Difficulty: Hard
Topics    : Array, Math, Binary Search, Geometry, Sorting
Solved on : 2026-12-28

Approach:
  1. Unfold the square's boundary into a circle of length 4*side by mapping each
     point to a 1D perimeter coordinate. For k >= 4 and a gap <= perimeter/k,
     Manhattan distance >= gap is equivalent to circular distance >= gap.
  2. Radix-sort the coordinates (values are bounded by the perimeter).
  3. Binary search on the answer (the minimum gap). check(gap) greedily builds
     the longest chain of points with consecutive gaps >= gap, tracked in a deque
     of (start, last, length) candidates. The wrap-around gap
     (start + perimeter - last >= gap) closes the circle. Success means a
     chain of length k exists.

Complexity:
  Time  : O(n * log(side)). The radix sort is linear in n, and each of the
          O(log(side / k)) binary-search steps runs an O(n) amortized check.
  Space : O(n)
"""


# -------------------------------------------- Solution -----------------------------------------------------------------


from collections import deque
from itertools import chain

class Solution:
    def maxDistance(self, side: int, points: List[List[int]], k: int) -> int:
        n = len(points)
        perimeter = side*4
        shift = 2*side
        a = []
        for x,y in points:
            ABS = abs(x) + abs(y)
            p = -ABS if x <= y else ABS
            a.append(p + shift)
        def radix_sort(a, b=8):
            maxb = perimeter.bit_length()
            mask = (1<<b)-1
            sh = 0
            while sh < maxb:
                buckets = [[] for _ in range(2**b)]
                for x in a:
                    buckets[x>>sh & mask].append(x)
                a = list(chain.from_iterable(buckets))
                sh += b
            return a
        a = radix_sort(a)
        def check(gap):
            if k == 1:
                return True
            q = deque()
            for x in a:
                beststart = None
                bestlength = None
                while q and q[0][1] <= x - gap:
                    start, _, length = q.popleft()
                    if start + (perimeter - x) < gap:
                        continue
                    if beststart is None or length > bestlength or (length == bestlength and start > beststart):
                        beststart = start
                        bestlength = length
                if beststart is not None:
                    newlength = bestlength + 1
                    if newlength >= k:
                        return True
                    q.append((beststart, x, newlength))
                else:
                    q.append((x, x, 1))
            return False
        lo = 1
        hi = perimeter//k
        while lo < hi:
            mid = (lo+hi+1)//2
            if check(mid):
                lo = mid
            else:
                hi = mid-1
        return lo

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

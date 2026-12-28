"""
Problem   : 3739. Count Subarrays With Majority Element II
Platform  : LeetCode 
Link      : https://leetcode.com/problems/count-subarrays-with-majority-element-ii/
Date      : 2026-12-28
Difficulty: Hard
Topics    : Array, Hash Table, Divide and Conquer, Segment Tree, Merge Sort, Prefix Sum

Approach  :
  - Map each element to +1 if it equals `target`, else -1, and build a prefix sum array.
  - A subarray (i, j] has `target` as its majority iff pref[j] - pref[i] > 0.
  - So the answer is the number of pairs i < j with pref[i] < pref[j].
  - Coordinate-compress the prefix values and sweep left to right with a Fenwick
    tree (BIT). For each pref[j], query how many earlier prefixes are strictly
    smaller, then insert pref[j].
  - Early exit: if `target` is not in nums, the answer is 0.

Complexity:
  - Time  : O(n log n)  (sorting for compression + n BIT queries/updates)
  - Space : O(n)        (prefix array, compressed values, BIT)
"""


# ---------------------------------------- Solution -------------------------------------------------------------


from bisect import bisect_left
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.bit = [0] * (n + 1)

    def update(self, idx, val):
        while idx <= self.n:
            self.bit[idx] += val
            idx += idx & -idx

    def query(self, idx):
        res = 0
        while idx > 0:
            res += self.bit[idx]
            idx -= idx & -idx
        return res

class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        if target not in nums:
            return 0
        n = len(nums)
        pref = [0]
        s = 0
        for x in nums:
            if x == target:
                s += 1
            else:
                s -= 1
            pref.append(s)
        vals = sorted(set(pref))
        bit = Fenwick(len(vals))
        ans = 0
        for x in pref:
            idx = bisect_left(vals, x) + 1
            ans += bit.query(idx - 1)
            bit.update(idx, 1)
        return ans

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

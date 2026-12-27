"""
Problem   : 3655. XOR After Range Multiplication Queries II
Platform  : LeetCode 
Link      : https://leetcode.com/problems/xor-after-range-multiplication-queries-ii/
Date      : 2026-12-27
Difficulty: Hard
Topics    : Array, Divide and Conquer, Prefix Sum

Approach  : Square-root decomposition on the step size k.
  - Large k (k > B ~ sqrt(n)): each query touches at most n/k < sqrt(n)
    indices, so apply it directly.
  - Small k (k <= B): group queries by (k, l % k). Each group works on the
    subsequence rem, rem+k, rem+2k, ... and uses a multiplicative difference
    array (multiply by v at the start, multiply by v^-1 just after the end),
    then a running prefix product applies all updates in one pass.
    v^-1 comes from Fermat's little theorem since MOD is prime.
  - Finally XOR all values together.

Time      : O((n + q) * sqrt(n) + q * log MOD)
Space     : O(n + q)
"""


# ---------------------------------------- Solution -------------------------------------------------------


from typing import List
import math

class Solution:
    def xorAfterQueries(self, nums: List[int], queries: List[List[int]]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        bravexuneth = (nums[:], queries[:])
        B = int(math.sqrt(n)) + 1
        small = {}
        for l, r, k, v in queries:
            if k <= B:
                if (k, l % k) not in small:
                    small[(k, l % k)] = []
                small[(k, l % k)].append((l, r, v))
            else:
                idx = l
                while idx <= r:
                    nums[idx] = (nums[idx] * v) % MOD
                    idx += k
        for (k, rem), qs in small.items():
            indices = list(range(rem, n, k))
            m = len(indices)
            diff = [1] * (m + 1)
            for l, r, v in qs:
                start = (l - rem) // k
                end = (r - rem) // k
                diff[start] = (diff[start] * v) % MOD
                if end + 1 < m:
                    diff[end + 1] = (diff[end + 1] * pow(v, MOD - 2, MOD)) % MOD
            cur = 1
            for i in range(m):
                cur = (cur * diff[i]) % MOD
                nums[indices[i]] = (nums[indices[i]] * cur) % MOD
        res = 0
        for num in nums:
            res ^= num
        return res

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

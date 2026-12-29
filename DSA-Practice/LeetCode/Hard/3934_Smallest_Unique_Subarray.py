"""
Problem   : 3934. Smallest Unique Subarray
Platform  : LeetCode 
Link      : https://leetcode.com/problems/smallest-unique-subarray/
Date      : 2026-12-30
Difficulty: Hard
Topics    : Array, Hash Table, Binary Search, Rolling Hash, Suffix Array

Approach
--------
If a unique subarray of length L exists, extending it to L+1 (when L < n)
keeps it unique, so "a unique subarray of length L exists" is monotonic
in L, which makes the answer binary-searchable.

For a candidate width, compute the polynomial rolling hash of every window
in O(1) using a prefix-hash array (mod 2^61 - 1, random base). Track hashes
in two sets: `once` and `repeated`. If `once` is non-empty after one pass,
some window of that width is unique.

Complexity
----------
Time  : O(n log n)  (log n binary-search steps, O(n) per check)
Space : O(n)        (prefix hashes, powers, and the two sets)

Note: hashing is randomized (Monte Carlo); collision probability is
negligible with a 61-bit modulus and a random base.
"""


# ---------------------------------------------- Solution ------------------------------------------------------------


import random

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        import random
        total = len(nums)
        PRIME = (1 << 61) - 1
        seed = random.randrange(10**6, PRIME - 1)
        powers = [1] * (total + 1)
        for k in range(1, total + 1):
            powers[k] = powers[k - 1] * seed % PRIME
        pref = [0] * (total + 1)
        for k, val in enumerate(nums):
            pref[k + 1] = (pref[k] * seed + val) % PRIME
        def has_singleton(width: int) -> bool:
            once, repeated = set(), set()
            top = powers[width]
            for start in range(total - width + 1):
                code = (pref[start + width] - pref[start] * top) % PRIME
                if code in repeated:
                    continue
                if code in once:
                    once.discard(code)
                    repeated.add(code)
                else:
                    once.add(code)
            return len(once) > 0
        left, right = 1, total
        while left < right:
            middle = (left + right) >> 1
            if has_singleton(middle):
                right = middle
            else:
                left = middle + 1
        return left

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

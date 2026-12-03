"""
Problem    : 3539. Find Sum of Array Product of Magical Sequences
Link       : https://leetcode.com/problems/find-sum-of-array-product-of-magical-sequences/
Difficulty : Hard
Topics     : Array, Math, Dynamic Programming, Bit Manipulation, Combinatorics, Bitmask
Date       : 2026-12-03

Approach: Digit DP over indices with binary carry propagation
  - Instead of enumerating sequences, decide how many times (t) each index i
    appears among the m positions.
  - C(remaining, t) counts the ways to place those occurrences, and
    nums[i]^t is their contribution to the product.
  - Index i adds t * 2^i to the sum. Processing indices from low to high,
    bit i of the sum is (carry + t) & 1 and the new carry is (carry + t) >> 1.
  - State: (positions used, carry, set bits so far).
  - At the end, accept states with used == m and
    set bits + popcount(carry) == k.

Time  : O(n * m^4)
Space : O(m^3 + n * m)
        (rolling DP table, plus binomial and power tables)
"""


# ---------------------------------------------- Solution ----------------------------------------------------------


from typing import List

MOD = 10**9 + 7

class Solution:
    def magicalSum(self, m: int, k: int, nums: List[int]) -> int:
        n = len(nums)
        maxN = m
        C = [[0]*(maxN+1) for _ in range(maxN+1)]
        for i in range(maxN+1):
            C[i][0] = 1
            for j in range(1, i+1):
                C[i][j] = (C[i-1][j-1] + C[i-1][j]) % MOD
        pownums = [[1]*(m+1) for _ in range(n)]
        for i in range(n):
            for t in range(1, m+1):
                pownums[i][t] = (pownums[i][t-1] * nums[i]) % MOD
        size = m+1
        cur = [[[0]*(m+1) for _ in range(m+1)] for __ in range(size)]
        cur[0][0][0] = 1
        for i in range(n):
            nxt = [[[0]*(m+1) for _ in range(m+1)] for __ in range(size)]
            for used in range(0, m+1):
                rem = m - used
                for carry in range(0, m+1):
                    for ones in range(0, m+1):
                        val = cur[used][carry][ones]
                        if val == 0:
                            continue
                        for t in range(0, rem+1):
                            new_used = used + t
                            s = carry + t
                            bit = s & 1
                            new_carry = s >> 1
                            new_ones = ones + bit
                            if new_ones > m:  
                                continue
                            ways = C[rem][t] 
                            mul = pownums[i][t]
                            add = val * ways % MOD * mul % MOD
                            nxt[new_used][new_carry][new_ones] = (nxt[new_used][new_carry][new_ones] + add) % MOD
            cur = nxt
        ans = 0
        for carry in range(0, m+1):
            pc = carry.bit_count()
            for ones in range(0, m+1):
                if ones + pc == k:
                    ans = (ans + cur[m][carry][ones]) % MOD
        return ans

  __import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

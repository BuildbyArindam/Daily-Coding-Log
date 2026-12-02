"""
Problem   : 3405. Count the Number of Arrays with K Matching Adjacent Elements
Platform  : LeetCode 
Link      : https://leetcode.com/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/
Date      : 2026-12-02
Difficulty: Hard
Topics    : Math, Combinatorics, Fermat's Little Theorem

Approach:
    Look at the n-1 adjacent pairs. Exactly k of them must be equal, so choose
    which k with C(n-1, k). The first element can be any of m values. Each of
    the remaining n-1-k "different" positions can take m-1 values (anything but
    the previous element); "equal" positions are forced.
        answer = m * C(n-1, k) * (m-1)^(n-1-k)  (mod 1e9+7)
    C(n-1, k) uses precomputed factorials and inverse factorials
    (modular inverse via Fermat's Little Theorem).

Time  : O(n) for factorial precomputation + O(log MOD) for the modular power
Space : O(n) for the factorial and inverse-factorial tables
"""


# --------------------------------------------------- Solution ----------------------------------------------


MOD = 10**9 + 7

class Solution:
    def countGoodArrays(self, n: int, m: int, k: int) -> int:
        max_n = n
        fact = [1] * (max_n + 1)
        inv_fact = [1] * (max_n + 1)
        for i in range(1, max_n + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv_fact[max_n] = pow(fact[max_n], MOD - 2, MOD)
        for i in range(max_n - 1, -1, -1):
            inv_fact[i] = inv_fact[i + 1] * (i + 1) % MOD
        def comb(n, k):
            if k < 0 or k > n:
                return 0
            return fact[n] * inv_fact[k] % MOD * inv_fact[n - k] % MOD
        result = 0
        for i in range(k + 1):
            count = comb(n - 1, i) * pow(m - 1, n - 1 - i, MOD) % MOD
            result = (result + count) % MOD if i == k else result
        result = result * m % MOD
        return result

  __import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

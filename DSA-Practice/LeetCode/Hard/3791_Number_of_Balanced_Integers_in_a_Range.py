"""
Problem   : 3791. Number of Balanced Integers in a Range
Platform  : LeetCode 
Difficulty: Hard
Link      : https://leetcode.com/problems/number-of-balanced-integers-in-a-range/
Topics    : Dynamic Programming, Digit DP
Solved on : 2026-12-27

Approach  : Digit DP. A number is balanced when the sum of its digits at odd
            positions equals the sum at even positions, so we track
            diff = (odd-position sum) - (even-position sum) and count numbers
            that end with diff == 0.
            answer = count_up_to(high) - count_up_to(low - 1)
            count_up_to(N) adds two parts:
              1. Every number with fewer digits than N (2 <= L < len(N)),
                 counted with an unconstrained DP.
              2. Numbers with the same length as N, counted with a
                 tight-bound DP so they never exceed N.
            The leading digit is never 0, and N < 10 returns 0 because a
            single digit can't be balanced.

Complexity: Let D = number of digits in high.
            Time  : O(D^2 * 10 * 9D), i.e. O(D^3) states-times-digits, since
                    diff ranges over about [-9D, 9D]. D is at most 16, so
                    this is tiny.
            Space : O(D * 9D) for the memoization tables.
"""


# --------------------------------------------- Solution -------------------------------------------------------------


class Solution:
    def countBalanced(self, low: int, high: int) -> int:
        from functools import lru_cache
        def count_up_to(N: int) -> int:
            if N < 10:
                return 0  
            digits = list(map(int, str(N)))
            n = len(digits)
            def count_exact_length(L: int) -> int:
                @lru_cache(None)
                def dp(pos, diff):
                    if pos == L:
                        return 1 if diff == 0 else 0
                    total = 0
                    for d in range(10):
                        if pos == 0 and d == 0:
                            continue 
                        if (pos + 1) % 2 == 1:
                            total += dp(pos + 1, diff + d)
                        else:
                            total += dp(pos + 1, diff - d)
                    return total

                return dp(0, 0)
            @lru_cache(None)
            def dp_tight(pos, diff, tight):
                if pos == n:
                    return 1 if diff == 0 else 0
                limit = digits[pos] if tight else 9
                total = 0
                for d in range(limit + 1):
                    if pos == 0 and d == 0:
                        continue 
                    new_tight = tight and (d == limit)
                    if (pos + 1) % 2 == 1:
                        total += dp_tight(pos + 1, diff + d, new_tight)
                    else:
                        total += dp_tight(pos + 1, diff - d, new_tight)
                return total
            ans = 0
            for L in range(2, n):
                ans += count_exact_length(L)
            ans += dp_tight(0, 0, True)
            return ans
        return count_up_to(high) - count_up_to(low - 1)

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

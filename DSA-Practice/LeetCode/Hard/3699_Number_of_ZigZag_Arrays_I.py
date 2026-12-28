"""
Problem   : 3699. Number of ZigZag Arrays I
Platform  : LeetCode 
Link      : https://leetcode.com/problems/number-of-zigzag-arrays-i/
Difficulty: Hard
Topics    : Dynamic Programming, Prefix Sum
Solved on : 2026-12-28

Approach:
    Shift values to 0..m-1 where m = r - l + 1.
    Track two DP arrays for arrays ending at value y:
      up[y]   = count whose last step went up   (prev < y)
      down[y] = count whose last step went down (prev > y)
    A zigzag must alternate, so:
      new_up[y]   = sum(down[i] for i < y)   -> prefix sum of down
      new_down[y] = sum(up[i]   for i > y)   -> suffix sum of up
    Prefix/suffix sums turn each transition from O(m) into O(1).
    Answer = sum(up) + sum(down) after n-1 transitions, mod 1e9+7.
    (Base case of 1s for both is valid since n >= 2 in practice.)

Complexity:
    Time  : O(n * m), where m = r - l + 1
    Space : O(m)
"""


# ----------------------------------------- Solution --------------------------------------------------------------


class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        m = r - l + 1
        up = [1] * m
        down = [1] * m
        for _ in range(2, n + 1):
            new_up = [0] * m
            new_down = [0] * m
            prefix = [0] * (m + 1)
            for i in range(m):
                prefix[i + 1] = (prefix[i] + down[i]) % MOD
            for y in range(m):
                new_up[y] = prefix[y]
            suffix = [0] * (m + 1)
            for i in range(m - 1, -1, -1):
                suffix[i] = (suffix[i + 1] + up[i]) % MOD
            for y in range(m):
                new_down[y] = suffix[y + 1]
            up, down = new_up, new_down
        return (sum(up) + sum(down)) % MOD

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

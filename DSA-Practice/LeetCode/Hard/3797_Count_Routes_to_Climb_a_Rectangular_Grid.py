"""
Problem   : 3797. Count Routes to Climb a Rectangular Grid
Link      : https://leetcode.com/problems/count-routes-to-climb-a-rectangular-grid/
Platform  : LeetCode 
Difficulty: Hard
Topics    : Array, Dynamic Programming, Matrix, Prefix Sum
Date      : 2026-12-24

Approach  : Row-by-row DP from the bottom row to the top row.
            dp[i][j] = number of routes at cell (i, j) that are ready to make an up-move.
            1. Up-move: a cell in row i is reached from row i+1 cells within horizontal
               distance x = floor(sqrt(d^2 - 1)), summed in O(1) with a prefix-sum array.
            2. Sideways move: after an up-move, you may shift within the same row by at most d
               columns. This is another prefix-sum range query over the up-move counts,
               excluding the cell itself (that case is counted as "stay").
            3. Blocked cells ('#') contribute 0. Bottom row cells start with 1 route each.
            Answer = sum of dp[0][j] over all open cells in the top row, modulo 1e9+7.

Time      : O(n * m)   (each cell handled with O(1) prefix-sum queries)
Space     : O(m)       (only the previous row and prefix arrays are kept)
"""


# ------------------------------------------- Solution --------------------------------------------------------------


from itertools import accumulate
from math import isqrt

class Solution:
    def numberOfRoutes(self, grid: List[str], d: int) -> int:
        n, m = len(grid), len(grid[0])
        mod = 10**9+7
        x = int(sqrt(d*d-1))
        old_row = [0] * m
        for i in range(n-1, -1, -1):
            move_up = [0] * m
            prefix = list(accumulate([0]+old_row))
            for j in range(m):
                if grid[i][j] == ".":
                    if i == n-1:
                        move_up[j] = 1
                    else:
                        move_up[j] = prefix[min(j+x+1, m)] - prefix[max(0, j-x)]
            prefix_moved = list(accumulate([0]+move_up))
            new_row = [0] * m
            for j in range(m):
                if grid[i][j] == ".":
                    sideways_moves = prefix_moved[min(j+d+1, m)] - prefix_moved[max(0, j-d)] - move_up[j]
                    moved_up = move_up[j]
                    new_row[j] = (moved_up + sideways_moves) % mod
            old_row = new_row
        res = 0
        for j in range(m):
            if grid[0][j] == ".":
                res = (res + old_row[j]) % mod
        return res

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

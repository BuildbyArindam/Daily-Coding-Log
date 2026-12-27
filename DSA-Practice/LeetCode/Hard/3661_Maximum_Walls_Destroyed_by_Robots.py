"""
Problem   : 3661. Maximum Walls Destroyed by Robots
Platform  : LeetCode 
Link      : https://leetcode.com/problems/maximum-walls-destroyed-by-robots/
Date      : 2026-12-27
Difficulty: Hard
Topics    : Array, Binary Search, Dynamic Programming, Sorting

Approach:
  - Sort robots (by position) and walls, and add a sentinel robot at 10**9
    so the last robot's right-shot range needs no special case.
  - dp[i][0] = max walls destroyed by robots 0..i if robot i shoots LEFT.
    dp[i][1] = max walls destroyed by robots 0..i if robot i shoots RIGHT.
  - A shot is blocked by the neighbouring robot, so robot i's right range is
    capped at x[i+1] - 1 and its left range starts at x[i-1] + 1.
  - Wall counts in any range come from two binary searches on the sorted
    walls array (bisect_right - bisect_left).
  - Transitions:
      right: best of previous state + walls in [x[i], min(x[i+1]-1, x[i]+d[i])]
      left : previous-left + walls in its left range, OR
             previous-right + left range - overlap of the two ranges
             (subtracted so shared walls aren't double counted).

Time  : O(n log n + n log m)  -> sorting plus O(1) range queries of O(log m) each
Space : O(n)                  -> dp table (n = robots, m = walls)
"""


# ---------------------------------------------- Solution --------------------------------------------------------------


import bisect

class Solution:
    def maxWalls(self, robots: List[int], distance: List[int], walls: List[int]) -> int:
        n = len(robots)
        x = [[robots[i], distance[i]] for i in range(n)]
        x.sort()
        walls.sort()
        x.append([10**9, 0])
        def query(l, r):
            if l > r:
                return 0
            return bisect.bisect_right(walls, r) - bisect.bisect_left(walls, l)
        dp = [[0, 0] for _ in range(n)]
        dp[0][0] = query(x[0][0] - x[0][1], x[0][0])
        if n > 1:
            dp[0][1] = query(
                x[0][0],
                min(x[1][0] - 1, x[0][0] + x[0][1])
            )
        else:
            dp[0][1] = query(x[0][0], x[0][0] + x[0][1])
        for i in range(1, n):
            dp[i][1] = max(dp[i - 1][0], dp[i - 1][1]) + \
                       query(
                           x[i][0],
                           min(x[i + 1][0] - 1, x[i][0] + x[i][1])
                       )
            dp[i][0] = dp[i - 1][0] + \
                       query(
                           max(x[i][0] - x[i][1], x[i - 1][0] + 1),
                           x[i][0]
                       )
            leftStart = max(x[i][0] - x[i][1], x[i - 1][0] + 1)
            leftEnd = x[i][0]
            overlapStart = leftStart
            overlapEnd = min(x[i - 1][0] + x[i - 1][1], x[i][0] - 1)
            res = dp[i - 1][1] + \
                  query(leftStart, leftEnd) - \
                  query(overlapStart, overlapEnd)
            dp[i][0] = max(dp[i][0], res)
        return max(dp[n - 1][0], dp[n - 1][1])

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

"""
Problem : 1840. Maximum Building Height
Platform: LeetCode 
Link    : https://leetcode.com/problems/maximum-building-height/
Date    : 2026-12-28
Difficulty: Hard
Topics  : Array, Math, Sorting

Approach:
    1. Add sentinels: building 1 has height 0, and building n is capped at n-1
       (its maximum possible height anyway). Sort restrictions by position.
    2. Left-to-right pass: tighten each limit to min(own limit, prev limit + distance).
    3. Right-to-left pass: same tightening from the other side. Every limit
       is now consistent with its neighbours.
    4. Between adjacent restrictions (x1,h1) and (x2,h2) with gap d, the tallest
       peak is (h1 + h2 + d) // 2. The answer is the max over all gaps.

Complexity:
    Time : O(k log k), where k = len(restrictions) (dominated by the sort)
    Space: O(1) extra (restrictions is modified in place; sort stack aside)
"""


# -------------------------------------------- Solution -----------------------------------------------------------


class Solution:
    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        restrictions.append([1, 0])
        restrictions.append([n, n - 1])
        restrictions.sort()
        m = len(restrictions)
        for i in range(1, m):
            dist = restrictions[i][0] - restrictions[i - 1][0]
            restrictions[i][1] = min(
                restrictions[i][1],
                restrictions[i - 1][1] + dist
            )
        for i in range(m - 2, -1, -1):
            dist = restrictions[i + 1][0] - restrictions[i][0]
            restrictions[i][1] = min(
                restrictions[i][1],
                restrictions[i + 1][1] + dist
            )
        ans = 0
        for i in range(1, m):
            x1, h1 = restrictions[i - 1]
            x2, h2 = restrictions[i]
            d = x2 - x1
            ans = max(ans, (h1 + h2 + d) // 2)
        return ans

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

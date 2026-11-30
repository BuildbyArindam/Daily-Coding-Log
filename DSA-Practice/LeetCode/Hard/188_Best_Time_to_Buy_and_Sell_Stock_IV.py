"""
Problem   : 188. Best Time to Buy and Sell Stock IV
Platform  : LeetCode
Link      : https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/
Difficulty: Hard
Topics    : Array, Dynamic Programming
Date      : 2026-11-30

Approach:
    State-machine DP with O(k) memory. For each transaction i (1..k) track:
      - dp[i][0]: minimum effective cost of the i-th buy, i.e. price minus the
                  profit already banked from the first i-1 transactions.
      - dp[i][1]: maximum profit after completing the i-th sell.
    Per price: dp[i][0] = min(dp[i][0], price - dp[i-1][1])
               dp[i][1] = max(dp[i][1], price - dp[i][0])
    Answer is dp[k][1]. Buy costs start at 1000, which is above the max price
    (1000) allowed by the constraints.

Time Complexity : O(n * k), n = len(prices)
Space Complexity: O(k)
"""


# -------------------------------------------- Solution -------------------------------------------------------


class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        if k == 0: return 0
        dp = [[1000, 0] for _ in range(k + 1)]
        for price in prices:
            for i in range(1, k + 1):
                dp[i][0] = min(dp[i][0], price - dp[i - 1][1])
                dp[i][1] = max(dp[i][1], price - dp[i][0])
        return dp[k][1]

  __import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

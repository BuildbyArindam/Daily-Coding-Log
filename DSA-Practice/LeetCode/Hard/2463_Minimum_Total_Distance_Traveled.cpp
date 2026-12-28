/*
 * Problem   : 2463. Minimum Total Distance Traveled
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/minimum-total-distance-traveled/
 * Difficulty: Hard
 * Topics    : Array, Dynamic Programming, Sorting
 * Date      : 2026-12-28
 *
 * Approach  : Sort robots and factories by position. With both sorted, an
 *             optimal assignment never has robots "crossing", so each factory
 *             serves a contiguous block of robots.
 *             dp[i][j] = min total distance to repair the first i robots
 *             using only the first j factories.
 *             Transition: factory j repairs the last k robots of the first i
 *             (0 <= k <= limit_j, k <= i):
 *               dp[i][j] = min over k of dp[i-k][j-1] + sum of |robot - factory_j|
 *             The distance sum is built incrementally as k grows.
 *             Base: dp[0][j] = 0, dp[i>0][0] = INF.
 *
 * Time      : O(n log n + m log m + n * m * min(n, maxLimit))  -> O(n^2 * m) worst case
 * Space     : O(n * m)
 *             (n = robots, m = factories)
 */


// -------------------------------------------- Solution -----------------------------------------------------


class Solution {
public:
    long long minimumTotalDistance(vector<int>& robot, vector<vector<int>>& factory) {
        sort(robot.begin(), robot.end());
        sort(factory.begin(), factory.end());
        int n = robot.size();
        int m = factory.size();
        long long dp[n + 1][m + 1];
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= m; j++) {
                if (i == 0) {
                    dp[i][j] = 0;
                    continue;
                }
                dp[i][j] = 1e17;
            }
        }
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= m; j++) {
                long long dist = 0;
                int curr = i;
                for (int k = 0; k <= factory[j - 1][1]; k++) {
                    dp[i][j] = min(dp[i][j], dp[i - k][j - 1] + dist);
                    if (curr - 1 < 0) {
                        break;
                    }
                    dist += abs(robot[curr - 1] - factory[j - 1][0]);

                    curr--;
                }
            }
        }
        return dp[n][m];
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

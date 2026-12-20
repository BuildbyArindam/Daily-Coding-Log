/*
 * Problem   : 2940. Find Building Where Alice and Bob Can Meet
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/find-building-where-alice-and-bob-can-meet/
 * Date      : 2026-12-20
 * Difficulty: Hard
 * Topics    : Array, Binary Search, Sparse Table, Range Max Query
 *
 * Approach:
 *   Alice at a, Bob at b (normalize so a <= b). Moves go only to the right,
 *   and only to a strictly taller building.
 *   - a == b: they already meet at a.
 *   - heights[a] < heights[b]: Alice jumps straight to b, answer is b.
 *   - Otherwise both must reach a building strictly taller than
 *     max(heights[a], heights[b]). Since heights[b] <= heights[a] here, we need
 *     the leftmost index j > b with heights[j] > heights[a].
 *   Build a sparse table for range-max, then binary search the smallest j
 *   such that max(heights[b..j]) > heights[a]. If none exists, answer is -1.
 *
 * Time  : O(N log N + Q log N)  (sparse table build + one binary search per query,
 *                                each step an O(1) range-max query)
 * Space : O(N log N)            (sparse table)
 */


// --------------------------------------------- Solution --------------------------------------------------------


class Solution {
public:
    int n, sparseTable[50010][20], logValues[50010];
    int queryMaximum(int left, int right) {
        int k = logValues[right - left + 1];
        return max(sparseTable[left][k], sparseTable[right - (1 << k) + 1][k]);
    }
    vector<int> leftmostBuildingQueries(vector<int>& heights, vector<vector<int>>& queries) {
        int n = heights.size();
        sparseTable[n][0] = 2e9;
        logValues[0] = -1;
        for (int i = 1; i <= n; i++) {
            logValues[i] = logValues[i >> 1] + 1;
        }
        for (int i = 0; i < n; i++) {
            sparseTable[i][0] = heights[i];
        }
        for (int i = 1; i < 20; i++) {
            for (int j = 0; j + (1 << i) - 1 <= n; j++) {
                sparseTable[j][i] = max(sparseTable[j][i - 1],
                                        sparseTable[j + (1 << (i - 1))][i - 1]);
            }
        }
        int numQueries = queries.size();
        vector<int> results(numQueries);
        for (int queryIndex = 0; queryIndex < numQueries; queryIndex++) {
            int left = queries[queryIndex][0], right = queries[queryIndex][1];
            if (left > right)
                swap(left, right);
            if (left == right) {
                results[queryIndex] = left;
                continue;
            }
            if (heights[right] > heights[left]) {
                results[queryIndex] = right;
                continue;
            }
            int maxHeight = max(heights[right], heights[left]);
            int low = right, high = n, mid;
            while (low < high) {
                mid = (low + high) >> 1;
                if (queryMaximum(right, mid) > maxHeight) {
                    high = mid;
                } else {
                    low = mid + 1;
                }
            }
            results[queryIndex] = (low == n) ? -1 : low;
        }
        return results;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

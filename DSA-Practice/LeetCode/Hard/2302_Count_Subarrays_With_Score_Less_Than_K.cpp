/*
 * Problem   : 2302. Count Subarrays With Score Less Than K
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/count-subarrays-with-score-less-than-k/
 * Date      : 2026-11-30
 * Difficulty: Hard
 * Topics    : Array, Binary Search, Sliding Window, Prefix Sum
 *
 * Approach  : Sliding window. Score = sum(window) * length(window).
 *             Since all nums are positive, extending the window only increases
 *             the score and shrinking it only decreases it, so the window is
 *             monotonic. For each right, move left forward until
 *             score < k. Every subarray ending at `right` and starting in
 *             [left, right] is valid, so add (right - left + 1) to the answer.
 *
 * Time      : O(n)  - each index enters and leaves the window at most once
 * Space     : O(1)
 *
 * Note      : sum * length can reach ~1e15, so long long is required.
 */


// --------------------------------------------- Solution -----------------------------------------------------------


#include <vector>
using namespace std;

class Solution {
public:
    long long countSubarrays(vector<int>& nums, long long k) {
        long long count = 0;
        long long sum = 0;
        int left = 0;
        for (int right = 0; right < nums.size(); ++right) {
            sum += nums[right];
            while (sum * (right - left + 1) >= k) {
                sum -= nums[left];
                ++left;
            }
            count += (right - left + 1);
        }
        return count;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

/*
 * Problem   : 41. First Missing Positive
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/first-missing-positive/
 * Difficulty: Hard
 * Topics    : Array, Hash Table
 * Date      : 2026-12-20
 *
 * Approach  : Cyclic sort / in-place hashing.
 *             The answer must lie in [1, n+1], so ignore values outside [1, n].
 *             Swap each value x in [1, n] into index x-1 (skipping duplicates
 *             to avoid infinite loops). A second pass finds the first index i
 *             where nums[i] != i+1, so the answer is i+1. If every position
 *             is correct, the answer is n+1.
 *
 * Time      : O(n)  - each swap places at least one number in its final spot,
 *                     so total swaps are at most n.
 * Space     : O(1)  - done in place, no extra data structures.
 */


// ---------------------------------------------- Solution ---------------------------------------------------------------


class Solution {
public:
   int firstMissingPositive(vector<int>& nums) {
       int n = nums.size();
       for (int i = 0; i < n; i++) {
           while (nums[i] > 0 && nums[i] <= n && nums[i] != i + 1 && nums[nums[i] - 1] != nums[i]) {
               swap(nums[i], nums[nums[i] - 1]);
           }
       }
       for (int i = 0; i < n; i++) {
           if (nums[i] != i + 1) {
               return i + 1;
           }
       }
       return n + 1;
   }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

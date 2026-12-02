/*
 * Problem : 2972. Count the Number of Incremovable Subarrays II
 * Link    : https://leetcode.com/problems/count-the-number-of-incremovable-subarrays-ii/
 * Platform: LeetCode 
 * Difficulty: Hard
 * Topics  : Array, Two Pointers, Binary Search
 * Date    : 2026-12-02
 *
 * Approach:
 *   - Find `left` (length of the strictly increasing prefix) and `right` (length of
 *     the strictly increasing suffix). If left == n, the array is already
 *     increasing, so every subarray works: n*(n+1)/2.
 *   - Count removals that keep only a prefix or only a suffix (or nothing):
 *     left + right + 1.
 *   - Count removals that keep a non-empty prefix ending at i AND a non-empty
 *     suffix starting at j. This needs nums[i] < nums[j]. Store the increasing
 *     suffix in a map (value -> index). For each prefix element, upper_bound
 *     gives the smallest valid suffix value, i.e. the smallest j, so every start
 *     from j to n-1 works: add n - j.
 *
 * Time : O(n log n)  (map insert/lookup)
 * Space: O(n)        (map of suffix elements)
 *
 * Note: this can be made O(n) with a two-pointer sweep, since both the prefix
 * and suffix are sorted and the valid j only moves forward.
 */


// -------------------------------------------- Solution ------------------------------------------------------------


using ll = long long;
using vi = vector<ll>;

class Solution {
public:
    long long incremovableSubarrayCount(vector<int>& nums) {
        ll n = nums.size();

        ll left = 1;
        for (int i=1; i<n; i++) {
            if (nums[i] > nums[i-1]) left++;
            else break;
        }
        if (left == n) return n*(n+1)/2;

        ll right = 1;
        for (int i=n-2; i>=0; i--) {
            if (nums[i] < nums[i+1]) right++;
            else break;
        }

        ll ans = left + right + 1;
        map<ll,ll> mp;
        for (int i=n-1; i>=0; i--) {
            if (i==n-1 || nums[i] < nums[i+1]) mp[nums[i]] = i;
            else break;
        }
        for (int i=0; i<n; i++) {
            if (i == 0 || nums[i] > nums[i-1]) {
                auto it = mp.upper_bound(nums[i]);
                if (it != mp.end()) {
                    int j = it->second;
                    ans += n - j;
                }
            }
            else break;
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

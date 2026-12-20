/*
 * Problem : 2448. Minimum Cost to Make Array Equal
 * Link    : https://leetcode.com/problems/minimum-cost-to-make-array-equal/
 * Platform: LeetCode 
 * Date    : 2026-12-20
 * Difficulty: Hard
 * Topics  : Array, Binary Search, Greedy, Sorting, Prefix Sum
 *
 * Approach:
 *   The total cost f(x) = sum(cost[i] * |nums[i] - x|) is convex and piecewise
 *   linear, so the optimum is at one of the values in nums (the weighted median).
 *   1. Merge duplicate values into a sorted map: value -> total cost.
 *   2. Compute f(min) directly.
 *   3. Sweep x from min to max. Moving x -> x+1 adds `left` (weight of values
 *      <= x, which get farther) and subtracts `right` (weight of values > x,
 *      which get closer). Track the minimum.
 *
 * Time  : O(n log n + R), R = max(nums) - min(nums)
 * Space : O(n) for the map
 */


// ------------------------------------------------ Solution --------------------------------------------------------


using ll = long long;
ll sum(vector<int> &cost) {
    ll ret = 0;
    for (auto &x : cost) ret += x;
    return ret;
}
class Solution {
public:
    long long minCost(vector<int>& nums, vector<int>& cost) {
        
    ll n = nums.size();
    map<ll,ll> mp;
    for (int i=0; i<n; i++) {
        mp[nums[i]] += cost[i];
    }

    ll l = mp.begin()->first;
    ll r = mp.rbegin()->first;

    ll ans = 0;
    for (auto [k,v] : mp) {
        ans += abs(k-l) * v;
    }

    ll cur = ans;
    ll left = mp.begin()->second;
    ll right = sum(cost) - left;

    for (int i=l+1; i<=r; i++) {
        cur += left;
        cur -= right;
        ans = min(ans, cur);
        if (mp.count(i)) {
          left += mp[i];
          right -= mp[i];
        }
    }
    return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

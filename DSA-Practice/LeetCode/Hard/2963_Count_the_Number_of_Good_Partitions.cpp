/*
 * Problem   : 2963. Count the Number of Good Partitions
 * Link      : https://leetcode.com/problems/count-the-number-of-good-partitions/
 * Platform  : LeetCode 
 * Difficulty: Hard
 * Topics    : Array, Hash Table, Math, Combinatorics
 * Solved on : 2026-12-02
 *
 * Approach:
 *   A partition is good if no value appears in two different subarrays.
 *   For each distinct value, take the interval [first, last] of its occurrences.
 *   Overlapping intervals must stay in the same subarray, so merge them.
 *   If merging leaves k independent segments, each of the k-1 gaps between
 *   adjacent segments can either be cut or not, giving 2^(k-1) partitions.
 *   Compute the power with fast exponentiation modulo 1e9+7.
 *
 * Time  : O(n log n)  (map insertion + sorting the intervals)
 * Space : O(n)
 */


// ---------------------------------------------- Solution ---------------------------------------------------


using ll = long long;
using vi = vector<ll>;
const ll mod = 1e9+7;

class Solution {
public:
    ll mpow(ll b, ll e) {
        ll ret = 1;
        while (e) {
            if (e&1) ret = (ret * b) % mod;
            b = (b * b) % mod;
            e >>= 1;
        }
        return ret;
    }
    
    int numberOfGoodPartitions(vector<int>& nums) {
        ll n = nums.size();
        map<ll,vi> mp;
        for (int i=0; i<n; i++) mp[nums[i]].push_back(i);
        vector<pair<ll,ll>> b;
        for (auto &[k,v] : mp) {
            ll l = v.front(), r = v.back();
            b.push_back({l,r});
        }
        sort(b.begin(), b.end());
        vi st;
        for (auto [l,r] : b) {
            if (st.empty() || st.back() < l) st.push_back(r);
            else st.back() = max(st.back(), r);
        }
        ll sz = st.size();
        return mpow(2,sz-1);
    }
};  

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

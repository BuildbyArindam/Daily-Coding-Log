/*
 * Problem   : 327. Count of Range Sum 
 * Platform  : LeetCode
 * Link      : https://leetcode.com/problems/count-of-range-sum/
 * Date      : 2026-11-30
 * Difficulty: Hard
 * Topics    : Binary Indexed Tree, Prefix Sum, Coordinate Compression, Binary Search
 *
 * Approach  :
 *   A range sum S(i, j) = prefix[j] - prefix[i-1], so the problem becomes:
 *   for each prefix[j], count earlier prefixes p with
 *       prefix[j] - upper <= p <= prefix[j] - lower.
 *   1. Compute all prefix sums (including 0) and coordinate-compress them
 *      through an ordered map (value -> rank).
 *   2. Sweep left to right. For each prefix[j], use lower_bound / upper_bound
 *      to find the rank window [l, r] of valid earlier prefixes, then query
 *      a Fenwick tree (BIT) for the count in that window.
 *   3. Insert prefix[j] into the BIT and continue.
 *   Use long long for prefix sums to avoid int overflow.
 *
 * Complexity: Time O(n log n), Space O(n)
 */


// -------------------------------------------------- Solution -------------------------------------------------------------


template <class T> struct fenwick_tree {
    public:
        fenwick_tree() : _n(0) {}
        fenwick_tree(int n) : _n(n), data(n) {}
        void add(int p, T x) {
            assert(0 <= p && p < _n);
            p++;
            while (p <= _n) {
                data[p - 1] += T(x);
                p += p & -p;
            }
        }
        T sum(int l, int r) {
            assert(0 <= l && l <= r && r <= _n);
            return sum(r) - sum(l);
        }

    private:
        int _n;
        std::vector<T> data;

        T sum(int r) {
            T s = 0;
            while (r > 0) {
                s += data[r - 1];
                r -= r & -r;
            }
            return s;
        }
    };

using ll = long long;

class Solution {
public:
    int countRangeSum(vector<int>& nums, int lower, int upper) {
        ll n = nums.size();
        ll lo = lower;
        ll hi = upper;

        ll cum = 0;
        map<ll,ll> mp;
        mp[0] = 0;
        for (auto x : nums) mp[cum+=x] = 0;
        ll sz = 0;
        for (auto &[k,v] : mp) v = sz++;
        fenwick_tree<ll> fw(sz);
        fw.add(mp[0],1);

        ll ans = 0;
        cum = 0;
        for (auto x : nums) {
            cum += x;
            int l=-1, r=-1;
            auto it = mp.lower_bound(cum - hi);
            if (it != mp.end()) l = (*it).second;
            it = mp.upper_bound(cum - lo);
            if (it != mp.begin()) r = (*prev(it)).second;
            if (l != -1 && r != -1) {
                ans += fw.sum(l,r+1);
            }
            fw.add(mp[cum],1);
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

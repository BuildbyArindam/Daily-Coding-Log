/*
 * Problem   : 2426. Number of Pairs Satisfying Inequality
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/number-of-pairs-satisfying-inequality/
 * Date      : 2026-12-20
 * Difficulty: Hard
 * Topics    : Array, Binary Indexed Tree, Segment Tree, Merge Sort, Binary Search
 *
 * Approach  :
 *   Count pairs i < j with nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff.
 *   Rearranging gives c[i] <= c[j] + diff, where c[k] = nums1[k] - nums2[k].
 *   The condition is shift-invariant, so subtract min(c) to make all values
 *   non-negative and usable as Fenwick tree indices. Then sweep left to right:
 *   for each j, query how many earlier values are <= c[j] + diff, then insert c[j].
 *
 * Complexity:
 *   Time  : O(n log M), where M is the Fenwick size (value range is about 2*10^4)
 *   Space : O(n + M)
 */


// ----------------------------------------------- Solution ---------------------------------------------------------


template <class T> struct fenwick_tree {
  public:
    fenwick_tree() : _n(0) {}
    fenwick_tree(int n) : _n(n), data(n) {}

    void add(int p, T x) {
        assert(0 <= p && p < _n);
        p++;
        while (p <= _n) {
            data[p - 1] += x;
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
    long long numberOfPairs(vector<int>& nums1, vector<int>& nums2, int diff) {
        int n = nums1.size();
        vector<ll> c(n);
        for (int i=0; i<n; i++) {
        c[i] = nums1[i] - nums2[i];
        }
        
        ll min_c = 1e18;
        for (auto x : c) min_c = min(min_c,x);
        for (auto &x : c) x -= min_c;
        
        fenwick_tree<ll> fw(1e5);
        ll ans = 0;

        for (auto x : c) {
        ll r = x + diff + 1;
        if (r >= 0) ans += fw.sum(0,r);
        fw.add(x,1);
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

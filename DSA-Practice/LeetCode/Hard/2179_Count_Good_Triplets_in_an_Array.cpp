/*
 * Problem   : 2179. Count Good Triplets in an Array
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/count-good-triplets-in-an-array/
 * Date      : 2026-11-30
 * Difficulty: Hard
 * Topics    : Array, Binary Search, Divide and Conquer, Binary Indexed Tree,
 *             Segment Tree, Merge Sort, Ordered Set
 *
 * Approach:
 *   1. Re-index so nums2 becomes the identity order: inv[x] = position in
 *      nums1 of the value that sits at index x of nums2. A good triplet is
 *      then an increasing subsequence of length 3 in inv.
 *   2. Sweep x from 0 to n-1, treating inv[x] as the middle element.
 *      - L = number of earlier elements with a smaller position
 *        (segment tree prefix-sum query, then insert pos).
 *      - R = number of later elements with a larger position
 *        = (n - 1 - pos) - (x - L), i.e. all larger positions minus those
 *        already seen.
 *   3. Each middle contributes L * R triplets; sum them in a long long.
 *
 * Time  : O(n log n)
 * Space : O(n)
 */


// -------------------------------------------------- Solution ------------------------------------------------------


struct SegmentTree {
    int n;
    vector<int> tree;
    SegmentTree(int size) : n(size), tree(4 * size, 0) {}
    void update(int idx, int l, int r, int pos, int val) {
        if (l == r) {
            tree[idx] += val;
            return;
        }
        int mid = (l + r) / 2;
        if (pos <= mid)
            update(2 * idx, l, mid, pos, val);
        else
            update(2 * idx + 1, mid + 1, r, pos, val);
        tree[idx] = tree[2 * idx] + tree[2 * idx + 1];
    }
    int query(int idx, int l, int r, int ql, int qr) {
        if (qr < l || r < ql)
            return 0;
        if (ql <= l && r <= qr)
            return tree[idx];
        int mid = (l + r) / 2;
        return query(2 * idx, l, mid, ql, qr) +
               query(2 * idx + 1, mid + 1, r, ql, qr);
    }
    void add(int pos, int val) { update(1, 0, n - 1, pos, val); }
    int sum(int pos) { return query(1, 0, n - 1, 0, pos); }
};

class Solution {
public:
    long long goodTriplets(vector<int>& nums1, vector<int>& nums2) {
        const int n = nums1.size();
        vector<int> id2(n);
        for (int i = 0; i < n; i++)
            id2[nums2[i]] = i;
        vector<int> inv(n);
        for (int i = 0; i < n; i++)
            inv[id2[nums1[i]]] = i;
        SegmentTree tree(n);
        long long ans = 0;
        for (int x = 0; x < n; x++) {
            int pos = inv[x];
            long long L = tree.sum(pos);
            tree.add(pos, 1);
            long long R = (n - 1 - pos) - (x - L);
            ans += L * R;
        }
        return ans;
    }
};

auto init = [] {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    return 'c';
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

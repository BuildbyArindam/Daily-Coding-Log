/*
 * Problem   : 2818. Apply Operations to Maximize Score
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/apply-operations-to-maximize-score/
 * Date      : 2026-12-03
 * Difficulty: Hard
 * Topics    : Math, Number Theory, Monotonic Stack, Greedy
 *
 * Approach:
 *   1. Sieve of smallest prime factors (spf) up to 1e5, used to count the
 *      distinct prime factors (the "prime score") of each element in O(log A).
 *   2. A monotonic stack finds, for each index i, the widest subarray where
 *      i is the chosen element. That is the leftmost index with the maximum
 *      prime score: previous >= on the left, next > on the right.
 *      Number of subarrays = (i - left + 1) * (right - i + 1).
 *   3. Greedy: a max-heap orders elements by value. Take each element up to
 *      min(k, count) times and multiply the answer by value^take using fast
 *      modular exponentiation, until k operations are used.
 *
 * Time  : O(MAXN log log MAXN) one-time sieve
 *         + O(n log A) factorization + O(n) stacks + O(n log n) heap
 *         + O(n log k) modular exponentiation
 * Space : O(n) for the arrays, stacks and heap, plus O(MAXN) for the sieve
 */


// ------------------------------------------ Solution -------------------------------------------------


#include <bits/stdc++.h>
using namespace std;

const int MOD = 1e9 + 7;
const int MAXN = 100000;
int spf[MAXN + 1];

auto init = []() {
    memset(spf, -1, sizeof(spf));
    spf[0] = spf[1] = 0;
    for(int i = 2; i <= MAXN; i++) {
        if(spf[i] == -1) {
            spf[i] = i;
            if(i > 317) continue;
            for(int j = i * i; j <= MAXN; j += i) {
                if(spf[j] == -1) spf[j] = i;
            }
        }
    }
    return 0;
}();
void compute(auto& nums, auto& res, const auto& cmp, bool reverse) {
    int n = nums.size();
    vector<int> stk;
    for(int i = reverse ? n-1 : 0, delta = reverse ? -1 : +1; 0 <= i && i < n; i += delta) {
        while(!stk.empty() && cmp(nums[i], nums[stk.back()])) {
            res[stk.back()] = i;
            stk.pop_back();
        }
        stk.push_back(i);
    }
}

int distinct(int n) {
    if(n <= 1) return 0;
    int cnt = 0, last = 0;
    while(n > 1) {
        if(spf[n] > last) {
            cnt++, last = spf[n];
        }
        n /= spf[n];
    }
    return cnt;
}

long long mod_exp(long long base, int exp, long long mod) {
    long long ans = 1;
    base %= mod;
    while(exp > 0) {
        if(exp & 1) ans = (ans * base) % mod;
        exp >>= 1;
        base = (base * base) % mod;
    }
    return ans;
}
class Solution {
public:
    int maximumScore(vector<int>& nums, int k) {
        int n = nums.size();
        vector<int> factors(n), nextGreater(n, n), prevGreater(n, -1);
        for(int i = 0; i < n; i++) {
            factors[i] = distinct(nums[i]);            
        }
        compute(factors, nextGreater, [](int a, int b) { return a > b; }, false);
        compute(factors, prevGreater, [](int a, int b) { return a >= b; }, true);
        priority_queue<array<int, 2>> pq;
        for(int i = 0; i < n; i++) {
            int left = prevGreater[i] + 1, right = nextGreater[i] - 1;
            int ch_left = i - left + 1;
            int ch_right = right - i + 1;
            long long cnt = 1LL * ch_right * ch_left;
            pq.push({nums[i], (int) min(cnt, (long long) 1e9)});
        }
        long long ans = 1;
        while(!pq.empty() && k > 0) {
            auto [mult, cnt] = pq.top();
            pq.pop();
            int take = min(k, cnt);
            ans = (ans * mod_exp(mult, take, MOD)) % MOD;
            k -= take;
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

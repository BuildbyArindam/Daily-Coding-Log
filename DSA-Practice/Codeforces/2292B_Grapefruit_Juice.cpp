/*
 * Problem   : 2292B - Grapefruit Juice
 * Platform  : Codeforces 
 * Link      : https://codeforces.com/problemset/problem/2292/B
 * Date      : 2027-01-01
 * Difficulty: 800
 * Topics    : Greedy, Sorting, Prefix Sums
 *
 * Approach:
 *   Sort the values ascending and build prefix sums. Replacing m groups of
 *   size k is best done on the m*k smallest values, so the result for a
 *   given m is (total - pre[m*k] + m*p). Try every feasible m
 *   (m = 0 .. n/k) and keep the maximum.
 *
 * Complexity:
 *   Time  : O(n log n) per test case (sorting dominates; the scan is O(n/k))
 *   Space : O(n) for the prefix sums
 */



// ---------------------------------------------------- Solution -------------------------------------------------------


#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

static ll bestJoy(vector<ll>& fruit, int group, ll bonus) {
    sort(fruit.begin(), fruit.end());
    int cnt = (int)fruit.size();
    vector<ll> pre(cnt + 1, 0);
    for (int i = 0; i < cnt; ++i) pre[i + 1] = pre[i] + fruit[i];

    ll total = pre[cnt];
    ll ans = total;
    for (int m = 1; (ll)m * group <= cnt; ++m) {
        ll used = pre[m * group];
        ll cur = total - used + (ll)m * bonus;
        ans = max(ans, cur);
    }
    return ans;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    cin >> T;
    while (T--) {
        int n, k;
        ll p;
        cin >> n >> k >> p;
        vector<ll> a(n);
        for (auto &x : a) cin >> x;
        cout << bestJoy(a, k, p) << "\n";
    }
    return 0;
}

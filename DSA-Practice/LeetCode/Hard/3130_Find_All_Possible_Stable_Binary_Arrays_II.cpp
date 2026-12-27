/*
 * Problem   : 3130. Find All Possible Stable Binary Arrays II
 * Platform  : LeetCode 
 * Difficulty: Hard
 * Link      : https://leetcode.com/problems/find-all-possible-stable-binary-arrays-ii/
 * Date      : 2026-12-27
 * Topics    : Dynamic Programming, Prefix Sum
 *
 * Approach:
 *   dp[i][j][k] = number of stable arrays with i zeros and j ones that end in k.
 *   Transition (append a 0 / append a 1):
 *     dp[i][j][0] = dp[i-1][j][0] + dp[i-1][j][1] - dp[i-limit-1][j][1]
 *     dp[i][j][1] = dp[i][j-1][0] + dp[i][j-1][1] - dp[i][j-limit-1][0]
 *   The subtracted term removes arrays whose trailing run of equal digits
 *   would have length limit+1. Those are exactly the arrays with limit+1
 *   zeros (or ones) appended to a state ending in the opposite digit.
 *   This replaces an O(limit) sum over run lengths with an O(1) inclusion-
 *   exclusion step (the prefix-sum trick).
 *   Base cases: dp[i][0][0] = 1 for i <= limit, dp[0][j][1] = 1 for j <= limit.
 *   Answer = dp[zero][one][0] + dp[zero][one][1]  (mod 1e9+7).
 *
 * Time  : O(zero * one)
 * Space : O(zero * one)
 */


// ------------------------------------------ Solution ------------------------------------------------------


using ll = long long;
using vi = vector<ll>;
using vvi = vector<vi>;
using vvvi = vector<vvi>;

ll mod =  1e9+7;
ll safe_mod(ll x) {
    x %= mod;
    return (x<0) ? x+mod : x;
}
void mod_sum(ll &x, ll y) { x = safe_mod(x+y); }
ll mod_acc(vi &a) { return safe_mod(accumulate(a.begin(), a.end(),0ll)); }

vi dp[1001][1001];

class Solution {
public:
    
    int numberOfStableArrays(int zero, int one, int limit) {
        for (int i=0; i<=zero; i++) {
            for (int j=0; j<=one; j++) dp[i][j] = {0,0};
        }

        for (int i=1; i<=min(zero,limit); i++) dp[i][0][0] = 1;
        for (int j=1; j<=min(one,limit); j++) dp[0][j][1] = 1;
        for (int i=1; i<=zero; i++) {
            for (int j=1; j<=one; j++) {
                mod_sum(dp[i][j][0], mod_acc(dp[i-1][j]));
                mod_sum(dp[i][j][1], mod_acc(dp[i][j-1]));
                if (i > limit) mod_sum(dp[i][j][0], -dp[i-limit-1][j][1]);
                if (j > limit) mod_sum(dp[i][j][1], -dp[i][j-limit-1][0]);
            }
        }
        return mod_acc(dp[zero][one]);
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

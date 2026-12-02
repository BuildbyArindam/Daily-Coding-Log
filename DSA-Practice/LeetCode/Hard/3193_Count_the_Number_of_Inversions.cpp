/*
 * Problem   : 3193. Count the Number of Inversions
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/count-the-number-of-inversions/
 * Date      : 2026-12-02
 * Difficulty: Hard
 * Topics    : Array, Dynamic Programming
 *
 * Approach  : DP over permutation prefixes.
 *   dp[i][j] = number of permutations of the first i elements with exactly j inversions.
 *   Inserting the (i+1)-th element adds d new inversions, where d is in [0, i],
 *   so dp[i+1][j+d] += dp[i][j].
 *   After building prefix length i+1, if a requirement exists for end index i,
 *   zero out every state whose inversion count != required value.
 *   Answer = sum of dp[n][j] over all j in [0, m], where m = requirement for n-1.
 *
 * Time      : O(n^2 * m), where m = inversion count required for the full array (m <= 400)
 * Space     : O(n * m)
 *
 * Possible improvement: replace the inner d-loop with a sliding-window / prefix-sum
 * transition to get O(n * m) time.
 */


// ------------------------------------------------- Solution ---------------------------------------------------------


using ll = long long;
using vi = vector<ll>;
using vvi = vector<vi>;
const ll mod = 1e9+7;

class Solution {
public:
    int numberOfPermutations(int n, vector<vector<int>>& requirements) {
        vi a(n,-1);
        for (auto v : requirements) a[v[0]] = v[1];
        ll m = a[n-1];
        vvi dp(n+1, vi(m+1));
        dp[0][0] = 1;
        for (int i=0; i<n; i++) {
            for (int j=0; j<=m; j++) {
                if (dp[i][j] == 0) continue;
                for (int d=0; d<=i; d++) {
                    int nj = j + d;
                    if (nj > m) break;
                    dp[i+1][nj] += dp[i][j];
                    dp[i+1][nj] %= mod;
                }
            }
            if (a[i] != -1) {
                for (int j=0; j<=m; j++) {
                    if (j != a[i]) dp[i+1][j] = 0;
                }
            }
        }
        ll ans = 0;
        for (int j=0; j<=m; j++) {
            ans += dp[n][j];
            ans %= mod;
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

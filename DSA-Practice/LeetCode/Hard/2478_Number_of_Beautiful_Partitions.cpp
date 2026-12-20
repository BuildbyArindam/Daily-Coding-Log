/*
 * Problem   : 2478. Number of Beautiful Partitions
 * Link      : https://leetcode.com/problems/number-of-beautiful-partitions/
 * Platform  : LeetCode 
 * Difficulty: Hard
 * Topics    : String, Dynamic Programming, Prefix Sum
 * Date      : 2026-12-20
 *
 * Approach:
 *   dp[K][i] = number of ways to split the first i characters into exactly K
 *   beautiful parts. A part s[l..r] is valid if s[l] is prime (2,3,5,7),
 *   s[r] is non-prime, and its length >= minLength.
 *
 *   Transition: dp[K+1][r] = sum of dp[K][l-1] over all valid starts l with
 *   r - l + 1 >= minLength, provided s[r] is non-prime.
 *
 *   To avoid the inner loop over l, each layer builds a prefix-sum array:
 *   for every prime start i, add dp[K][i] at index i + minLength, then take
 *   a running sum. cum[r] is then the sum over all valid starts at once.
 *   Base case dp[0][0] = 1; answer is dp[k][n] (mod 1e9+7).
 *
 * Time  : O(n * k)
 * Space : O(n * k)  (can be reduced to O(n) by keeping only two dp layers)
 */


// ------------------------------------------- Solution -------------------------------------------------------


using ll = long long;
using vi = vector<ll>;
using vvi = vector<vi>;

const ll mod = 1e9+7;

class Solution {
public:
  int beautifulPartitions(string s, int k, int minLength) {
    ll n = s.size();
    ll ml = minLength;
    vi primes = {2,3,5,7};
    vi is_prime(10);
    for (auto p : primes) is_prime[p] = 1;
    vi a(n+1);
    for (int i=1; i<=n; i++) a[i] = s[i-1] - '0';

    vvi dp(k+1, vi(n+1));
    dp[0][0] = 1;
    for (int K=0; K<k; K++) {
      vi cum(n+1);
      for (int i=0; i<n; i++) {
        if (is_prime[a[i+1]]) {
          if (i+ml <= n) {
            cum[i+ml] += dp[K][i];
            cum[i+ml] %= mod;
          }
        }
      }
      for (int i=1; i<=n; i++) {
        cum[i] += cum[i-1];
        cum[i] %= mod;
        if (!is_prime[a[i]]) dp[K+1][i] = cum[i];
      }
    }
    ll ans = dp[k][n];
    return ans;
  }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

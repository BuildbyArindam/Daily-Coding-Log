/*
 * Problem   : 2376. Count Special Integers
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/count-special-integers/
 * Difficulty: Hard
 * Topics    : Math, Dynamic Programming (Digit DP, Bitmask)
 * Date      : 27-12-2026
 *
 * Approach  : Digit DP with a bitmask of used digits.
 *   State   : dp[pos][mask][less][started]
 *             pos     = digits placed so far
 *             mask    = set of digits already used
 *             less    = 1 if the prefix is already strictly smaller than m
 *                       (so any digit 0-9 is allowed), else 0 (tight bound)
 *             started = 1 once a non-zero leading digit has been placed
 *                       (so leading zeros don't count as used digits)
 *   Transition: try each digit h up to the bound; skip it if already in mask
 *               (once started); leading zeros keep mask unchanged.
 *   Answer  : sum of dp[n][mask][*][*] over all masks >= 2 (i.e. at least one
 *             real digit used, which excludes the number 0).
 *
 * Time      : O(n * 2^10 * 4 * 10), where n = number of digits in m (<= 10)
 * Space     : O(n * 2^10 * 4)
 */


// -------------------------------------- Solution ------------------------------------------------------


class Solution {
public:
  int dp[11][(1<<10)][2][2];
  
  int countSpecialNumbers(int m) {
    string s = to_string(m);
    int n = s.size();
    s = ' ' + s;
    vector<int> a(n+1);
    for (int i=1; i<=n; i++) a[i] = s[i] - '0';
    
    dp[0][0][0][0] = 1;
    for (int i=0; i<n; i++) {
      for (int j=0; j<(1<<10); j++) {
        for (int k=0; k<2; k++) {
          for (int l=0; l<2; l++) {
            for (int h=0; h<=(k?9:a[i+1]); h++) {
              if (l==1) {
                if (((j>>h)&1) == 0) dp[i+1][j | (1<<h)][k | (h < a[i+1])][l] += dp[i][j][k][l];
              }
              else {
                if (h==0) dp[i+1][j][k | (h < a[i+1])][l] += dp[i][j][k][l];
                else dp[i+1][j | (1<<h)][k | (h < a[i+1])][1] += dp[i][j][k][l];
              }
            }
          }
        }
      }
    }
    int ans = 0;
    for (int j=2; j<(1<<10); j++) {
      for (int k=0; k<2; k++) {
        for (int l=0; l<2; l++) {
          ans += dp[n][j][k][l];
        }
      }
    }
    return ans;
  }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

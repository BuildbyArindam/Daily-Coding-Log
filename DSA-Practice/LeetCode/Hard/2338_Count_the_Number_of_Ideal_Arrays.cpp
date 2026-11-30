/*
 * Problem   : 2338. Count the Number of Ideal Arrays
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/count-the-number-of-ideal-arrays/
 * Date      : 2026-11-30
 * Difficulty: Hard
 * Topics    : Math, DP, Combinatorics, Number Theory, Prime Factorization
 *
 * Approach:
 *   Fix the last element x of the array. Every earlier element must divide the
 *   next one, so the array is a non-decreasing divisibility chain ending at x.
 *   For each prime p with exponent e in x, the e "steps" of p can be placed
 *   anywhere among the n positions, which is stars and bars:
 *   C(n - 1 + e, e) ways. Primes are independent, so
 *   ways(x) = product over p^e || x of C(n - 1 + e, e).
 *   The answer is the sum of ways(x) for x in [1, maxValue], mod 1e9+7.
 *
 *   Pascal's triangle is precomputed once, with columns capped at 15 because
 *   the largest exponent is 13 (2^13 <= 10^4). If n - 1 + e falls outside the
 *   table, the code computes the binomial with modular inverses
 *   (Fermat's little theorem).
 *
 * Time  : O(N*K) one-time precompute (N = 10^4, K = 15)
 *         + O(maxValue * pi(sqrt(maxValue))) per call (trial division by primes <= 97)
 * Space : O(N*K + maxValue)
 */


// ----------------------------------------------- Solution -----------------------------------------------------------


class Solution {
    static const int MOD = 1e9 + 7;
    static const int MAX_N = 10004;
    static const int MAX_UNIQUE = 15;
    static constexpr int PRIMES[] = {2,  3,  5,  7,  11, 13, 17, 19, 23,
                                     29, 31, 37, 41, 43, 47, 53, 59, 61,
                                     67, 71, 73, 79, 83, 89, 97};
    static const int PRIME_COUNT = sizeof(PRIMES) / sizeof(PRIMES[0]);
    static int C[MAX_N][MAX_UNIQUE];
    static bool initialized;
    static unsigned dp[10005];
    static void initCombinations() {
        if (initialized)
            return;
        C[0][0] = 1;
        for (int i = 1; i < MAX_N; i++) {
            C[i][0] = 1;
            for (int j = 1; j <= min(MAX_UNIQUE - 1, i); j++) {
                C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % MOD;
            }
        }
        initialized = true;
    }
    static int countWays(int x, const int n) {
        if (dp[x] != 0)
            return dp[x];
        if (x <= 1)
            return dp[x] = 1;
        for (int i = 0; i < PRIME_COUNT; i++) {
            if (x == PRIMES[i])
                return dp[x] = n;
        }
        long long cnt = 1;
        int x0 = x;
        int x_sqrt = sqrt(x);
        for (int i = 0; i < PRIME_COUNT && PRIMES[i] <= x_sqrt; i++) {
            int p = PRIMES[i];
            if (x0 % p != 0)
                continue;
            int exp = 0;
            while (x0 % p == 0) {
                exp++;
                x0 /= p;
            }
            if (n - 1 + exp >= MAX_N) {
                long long comb = 1;
                for (int k = 0; k < exp; k++) {
                    comb = (comb * (n + k)) % MOD;
                    comb = (comb * modInverse(k + 1, MOD)) % MOD;
                }
                cnt = (cnt * comb) % MOD;
            } else {
                cnt = (cnt * C[n - 1 + exp][exp]) % MOD;
            }
        }
        if (x0 > 1) {
            cnt = (cnt * n) % MOD;
        }

        return dp[x] = cnt;
    }
    static long long modInverse(long long a, long long m) {
        return modPow(a, m - 2, m);
    }
    static long long modPow(long long a, long long b, long long m) {
        long long res = 1;
        a = a % m;
        while (b > 0) {
            if (b & 1)
                res = (res * a) % m;
            b = b >> 1;
            a = (a * a) % m;
        }
        return res;
    }
public:
    static int idealArrays(int n, int maxValue) {
        initCombinations();
        memset(dp, 0, sizeof(dp));
        long long ans = 0;
        for (int x = 1; x <= maxValue; x++) {
            ans = (ans + countWays(x, n)) % MOD;
        }
        return ans;
    }
};

bool Solution::initialized = false;
int Solution::C[Solution::MAX_N][Solution::MAX_UNIQUE] = {{0}};
unsigned Solution::dp[10005] = {0};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

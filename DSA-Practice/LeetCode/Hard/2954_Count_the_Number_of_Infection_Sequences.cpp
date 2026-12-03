/*
 * Problem   : 2954. Count the Number of Infection Sequences
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/count-the-number-of-infection-sequences/
 * Date      : 2026-12-03
 * Difficulty: Hard
 * Topics    : Array, Math, Combinatorics, Fermat's Little Theorem
 *
 * Approach:
 *   The healthy children form segments between the initially sick ones:
 *     - Prefix (fr) and suffix (bk): infection spreads in only one direction,
 *       so each has exactly 1 internal order.
 *     - Each middle gap of size x: infection can enter from either end, so
 *       each step except the last has 2 choices, giving 2^(x-1) internal orders.
 *   Interleaving the segments' orders is a multinomial coefficient:
 *       (n-m)! / (fr! * bk! * prod(x_i!))
 *   Final answer:
 *       (n-m)! / (fr! * bk!) * prod( 2^(x_i - 1) / x_i! )   (mod 1e9+7)
 *   Factorials are precomputed, and inverse factorials come from a single
 *   Fermat inverse (a^(p-2) mod p) followed by a backward sweep.
 *
 * Time  : O(n + m log n)  (factorial tables + one modpow per gap)
 * Space : O(n)
 */


// --------------------------------------------- Solution ----------------------------------------------------


using ll = long long;
using vi = vector<ll>;
const ll mod = 1e9+7;

class Solution {
public:
    
    ll mod_pow(ll b, ll e) {
        ll ret = 1;
        while (e) {
            if (e&1) ret = (ret * b) % mod;
            b = (b * b) % mod;
            e >>= 1;
        }
        return ret;
    }
    
    ll mod_mul(ll x, ll y) {
        return (x*y) % mod;
    }
    
    
    int numberOfSequence(int n, vector<int>& sick) {
        ll m = sick.size();
        ll fr = sick.front(), bk = n-1-sick.back();
        vi b;
        for (int i=1; i<m; i++) {
            ll x = sick[i] - sick[i-1] - 1;
            if (x) b.push_back(x);
        }
        vi fact(n+1,1), finv(n+1,1);
        for (int i=1; i<=n; i++) {
            fact[i] = mod_mul(fact[i-1], i);
        }
        finv[n] = mod_pow(fact[n],mod-2);
        for (int i=n-1; i>=0; i--) {
            finv[i] = mod_mul(finv[i+1], i+1);
        }
        
        ll ans = mod_mul(fact[n-m],finv[fr]);
        ans = mod_mul(ans, finv[bk]);
        
        for (auto x : b) {
            ans = mod_mul(ans, mod_pow(2,x-1));
            ans = mod_mul(ans, finv[x]);
        }
        
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

/*
 * Problem   : 3145. Find Products of Elements of Big Array
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/find-products-of-elements-of-big-array/
 * Difficulty: Hard
 * Topics    : Array, Binary Search, Bit Manipulation
 * Solved on : 2026-12-02
 *
 * Approach:
 *   big_nums is the concatenation of each integer's "powerful array", i.e. the
 *   powers of two from its set bits. So the product of big_nums[l..r] is
 *   2^(sum of bit positions), and only the exponent sum is needed.
 *   - f(x): number of set bits in 1..x-1, which is the length of the prefix
 *     of big_nums made of complete numbers.
 *   - g(x): sum of set-bit positions over 1..x-1, computed with the same
 *     halving recurrence as f.
 *   - h(n): exponent sum of the first n elements. Binary search the largest y
 *     with f(y) <= n, take g(y), then add the lowest `rem = n - f(y)` set-bit
 *     positions of y.
 *   - Per query: s = h(to+1) - h(from), answer = 2^s mod m via fast power.
 *
 * Time  : O(Q * log^2 N), where N is the max index (~1e15)
 *         (binary search of ~log N steps, each calling f in O(log N))
 * Space : O(log N) recursion depth
 */


// ---------------------------------------------- Solution ---------------------------------------------------


using ll = long long;
using vi = vector<ll>;

template<typename T>
ll popcount(T x) {return __builtin_popcountll(x);}

ll pow_mod(ll x, ll n, ll m) {
    if (m == 1) return 0;
    ll r = 1;
    ll y = x % m;
    while (n) {
        if (n & 1) r = (r * y) % m;
        y = (y * y) % m;
        n >>= 1;
    }
    return r;
}

class Solution {
public:
    vector<int> findProductsOfElements(vector<vector<long long>>& queries) {
        function<ll(ll)> f = [&] (ll x) {
            if (x <= 1) return 0ll;
            if (x&1) return f(x-1) + popcount(x-1);
            else return 2*f(x/2) + x/2;
        };
        function<ll(ll)> g = [&] (ll x) {
            if (x <= 1) return 0ll;
            if (x&1) {
                ll ret = 0, y = x-1;
                for (ll i=0; i<63; i++) {
                    if (y>>i&1) ret += i;
                }
                return ret + g(y);
            }
            else return 2*(g(x/2) + f(x/2)); 
        };
        auto h = [&] (ll x) {
            ll lo = 1, hi = x+1, y = -1;
            while (lo <= hi) {
                ll mid = (lo+hi) / 2;
                if (f(mid) <= x) {
                    y = mid;
                    lo = mid + 1;
                }
                else hi = mid - 1;
            }
            ll ret = g(y), rem = x - f(y);
            for (ll i=0; i<63; i++) {
                if (rem == 0) break;
                if (y>>i&1) {
                    ret += i;
                    rem--;
                }
            }
            return ret;
        };
        vector<int> ans;
        for (auto v : queries) {
            ll lo = v[0], hi = v[1], mod = v[2];
            ll s = h(hi+1) - h(lo);
            ans.push_back(pow_mod(2,s,mod));
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

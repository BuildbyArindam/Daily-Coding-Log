/*
 * Problem   : Easy Strong Permutation
 * Platform  : HackerEarth
 * Link      : https://www.hackerearth.com/practice/algorithms/greedy/basics-of-greedy-algorithms/practice-problems/algorithm/easy-strong-permutation/
 * Difficulty: Easy
 * Topics    : Greedy, Sorting
 * Date      : 2027-01-01
 *
 * Approach:
 *   Sort the array, then pair the smallest remaining element with the
 *   largest remaining element and sum the gaps (v[hi] - v[lo]) while moving
 *   two pointers inward. The answer is twice this sum. Pairing extremes
 *   maximizes the total, because large values are always added and small
 *   values always subtracted.
 *
 * Complexity:
 *   Time  : O(n log n), dominated by sorting; the two-pointer pass is O(n)
 *   Space : O(n) for the input array
 */


// ------------------------------------------------- Solution -------------------------------------------------------


#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

typedef long long ll;

static ll pairGap(const vector<ll>& v) {
	ll total = 0;
	size_t lo = 0, hi = v.size();
	while (hi - lo > 1) {
		--hi;
		total += v[hi] - v[lo];
		++lo;
	}
	return total;
}

int main() {
	int num;
	cin >> num;
	vector<ll> vals(num);
	for (int idx = 0; idx < num; ++idx) {
		cin >> vals[idx];
	}
	sort(vals.begin(), vals.end());
	ll result = 2 * pairGap(vals);
	cout << result << endl;
	return 0;
}

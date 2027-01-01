/*
 * Problem   : One Loom, Many Deadlines
 * Platform  : Unstop 
 * Link      : https://unstop.com/code/practice/683780
 * Solved on : 2027-01-01
 * Difficulty: Hard
 * Topics    : Greedy, Segment Tree (Lazy Propagation), Coordinate Compression,
 *             Scheduling Feasibility
 *
 * Approach:
 *   Unit-time jobs with deadlines and payouts, processed online. After each
 *   job, print the maximum total payout of a feasible schedule.
 *   - Deadlines are capped at n. A lazy segment tree over days 1..n stores
 *     slack(t) = t - (#selected jobs with deadline <= t). Adding a job with
 *     deadline d does a range add of -1 on [d, n]. The schedule is feasible
 *     iff min slack >= 0.
 *   - If feasibility breaks, descend the tree to find the first day t with
 *     negative slack. The job to evict must have deadline <= t, so take the
 *     minimum-payout selected job among them and drop it (range add +1 on
 *     [its deadline, n]).
 *   - Jobs are ranked by (deadline, payout), so "deadline <= t" is a prefix of
 *     the ranking. A second segment tree, a min-tree of (payout, id), answers
 *     that prefix-min query in O(log n).
 *   - The running total is total += new - evicted. The last line prints the
 *     number of jobs kept and the smallest payout among them.
 *
 * Time  : O(n log n)
 * Space : O(n)
 */


// ------------------------------------------ Solution ------------------------------------------------------------


#include <cmath>
#include <cstdio>
#include <vector>
#include <iostream>
#include <algorithm>
using namespace std;

typedef long long i64;
typedef pair<i64, int> PII;

static int days;
static vector<i64> lo, pend;

static void construct(int id, int a, int b) {
    pend[id] = 0;
    if (a == b) { lo[id] = a; return; }
    int m = (a + b) >> 1;
    construct(id * 2, a, m);
    construct(id * 2 + 1, m + 1, b);
    lo[id] = min(lo[id * 2], lo[id * 2 + 1]);
}

static inline void spread(int id) {
    if (pend[id] != 0) {
        for (int c = id * 2; c <= id * 2 + 1; ++c) {
            lo[c] += pend[id];
            pend[c] += pend[id];
        }
        pend[id] = 0;
    }
}

static void shift(int id, int a, int b, int x, int y, i64 v) {
    if (y < a || b < x) return;
    if (x <= a && b <= y) { lo[id] += v; pend[id] += v; return; }
    spread(id);
    int m = (a + b) >> 1;
    shift(id * 2, a, m, x, y, v);
    shift(id * 2 + 1, m + 1, b, x, y, v);
    lo[id] = min(lo[id * 2], lo[id * 2 + 1]);
}

static int firstNegative() {
    int id = 1, a = 1, b = days;
    while (a < b) {
        spread(id);
        int m = (a + b) >> 1;
        if (lo[id * 2] < 0) { id = id * 2; b = m; }
        else { id = id * 2 + 1; a = m + 1; }
    }
    return a;
}

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<int> dl(n);
    vector<i64> pay(n);
    for (int i = 0; i < n; ++i) { scanf("%d", &dl[i]); if (dl[i] > n) dl[i] = n; }
    for (int i = 0; i < n; ++i) scanf("%lld", &pay[i]);

    days = n;
    lo.assign(4 * n + 4, 0);
    pend.assign(4 * n + 4, 0);
    construct(1, 1, days);

    vector<int> idx(n);
    for (int i = 0; i < n; ++i) idx[i] = i;
    sort(idx.begin(), idx.end(), [&](int x, int y) {
        if (dl[x] != dl[y]) return dl[x] < dl[y];
        return pay[x] < pay[y];
    });
    vector<int> slot(n);
    for (int k = 0; k < n; ++k) slot[idx[k]] = k;

    vector<int> upto(n + 2, 0);
    for (int i = 0; i < n; ++i) upto[dl[i]]++;
    for (int t = 1; t <= n; ++t) upto[t] += upto[t - 1];

    int W = 1;
    while (W < n) W <<= 1;
    const PII NONE(4000000000000000000LL, -1);
    vector<PII> mt(2 * W, NONE);

    auto put = [&](int pos, PII v) {
        pos += W;
        mt[pos] = v;
        for (pos >>= 1; pos >= 1; pos >>= 1)
            mt[pos] = min(mt[pos * 2], mt[pos * 2 + 1]);
    };
    auto prefMin = [&](int cnt) {
        PII r = NONE;
        int l = W, h = W + cnt;
        while (l < h) {
            if (l & 1) r = min(r, mt[l++]);
            if (h & 1) r = min(r, mt[--h]);
            l >>= 1; h >>= 1;
        }
        return r;
    };

    i64 total = 0;
    for (int i = 0; i < n; ++i) {
        int d = dl[i];
        shift(1, 1, days, d, days, -1);
        put(slot[i], PII(pay[i], i));
        if (lo[1] >= 0) {
            total += pay[i];
        } else {
            int t = firstNegative();
            PII worst = prefMin(upto[t]);
            int who = worst.second;
            put(slot[who], NONE);
            total += pay[i] - worst.first;
            if (who == i) {
                shift(1, 1, days, d, days, +1);
            } else {
                shift(1, 1, days, dl[who], days, +1);
            }
        }
        printf("%lld\n", total);
    }

    int kept = 0;
    i64 smallest = 0;
    PII all = mt[1];
    for (int k = 0; k < n; ++k)
        if (mt[W + k] != NONE) ++kept;
    smallest = all.first;
    printf("%d %lld\n", kept, smallest);
    return 0;
}

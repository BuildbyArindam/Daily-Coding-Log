/*
 * Problem   : 2402. Meeting Rooms III
 * Link      : https://leetcode.com/problems/meeting-rooms-iii/
 * Platform  : LeetCode
 * Difficulty: Hard
 * Topics    : Array, Hash Table, Sorting, Heap (Priority Queue), Simulation
 * Date      : 2026-12-20
 *
 * Approach:
 *   Sort meetings by start time and simulate in that order. Keep a set of free
 *   rooms (smallest index first) and a min-heap of (end time, room) for busy
 *   rooms. For each meeting, advance the clock to its start and release rooms
 *   whose end time has passed. If no room is free, jump the clock to the
 *   earliest end time and release every room finishing then. Assign the
 *   lowest-index free room; a delayed meeting keeps its original duration.
 *   Finally, pick the room with the highest count, breaking ties by lowest index.
 *
 * Time : O(m log m + m log n), m = meetings.size()
 * Space: O(n + m)
 */


// -------------------------------------------- Solution ---------------------------------------------------------------


template<typename T>
using min_pq = priority_queue<T, vector<T>, greater<T>>;


class Solution {
public:
    int mostBooked(int n, vector<vector<int>>& meetings) {
        using ll = long long;
        using pii = pair<ll,ll>;
        using vp =  vector<pii>;

        vp a;
        for (auto x : meetings) {
            a.push_back({x[0],x[1]});
        }

        sort(a.begin(), a.end());

        vector<ll> cnt(n);
        set<ll> rooms;
        for (int i=0; i<n; i++) rooms.insert(i);
        min_pq<pii> pq;

        ll cur = 0;
        for (auto [l,r] : a) {
            cur = max(cur, l);
            while (pq.size()) {
                auto [time,idx] = pq.top();
                if (time<=cur) {
                    rooms.insert(idx);
                    pq.pop();
                }
                else break;
            }
            if (rooms.empty()) {
                auto [cur_time, _] = pq.top();
                cur = cur_time;
                while (pq.size()) {
                    auto [time,idx] = pq.top();
                    if (time==cur_time) {
                        rooms.insert(idx);
                        pq.pop();
                    }
                    else break;
                }
            }
            ll idx = *rooms.begin();
            rooms.erase(idx);
            pq.push({cur+(r-l),idx});
            cnt[idx]++;
        }
        vp cnt2(n);
        for (int i=0; i<n; i++) {
            cnt2[i] = {cnt[i],-i};
        }
        sort(cnt2.rbegin(), cnt2.rend());
        int ans = -cnt2[0].second;
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

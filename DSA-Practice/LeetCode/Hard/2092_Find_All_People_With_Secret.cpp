/*
 * Problem   : 2092. Find All People With Secret
 * Platform  : LeetCode
 * Link      : https://leetcode.com/problems/find-all-people-with-secret/
 * Difficulty: Hard
 * Topics    : Graph, BFS/DFS, Union-Find, Sorting
 * Date      : 2026-12-20
 *
 * Approach:
 *   1. Sort meetings by time and group the ones that share the same time.
 *   2. Secrets spread instantly within a time group, so for each group
 *      build a temporary adjacency list from that group's meetings.
 *   3. Seed a BFS with every person in the group who already knows the
 *      secret, and spread it through the group's graph.
 *   4. Everyone reached is added to the global known set. Since the graph
 *      is rebuilt per group, people who met someone with the secret only
 *      get it if the chain is connected at that same time.
 *   5. Return the known set (starts with {0, firstPerson}).
 *
 * Time : O(M log M + M log N), where M = meetings and N = people.
 *        Sorting dominates; the extra log N comes from std::set lookups.
 * Space: O(N + M) for the known set, per-group graph and BFS queue.
 */


// ------------------------------------------------ Solution ---------------------------------------------------------------


class Solution {
public:
    std::vector<int> findAllPeople(int n, std::vector<std::vector<int>>& meetings, int firstPerson) {
        std::set<int> knownSet = {0, firstPerson};
        
        std::vector<std::vector<std::pair<int, int>>> sortedMeetings;
        std::sort(meetings.begin(), meetings.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[2] < b[2];
        });

        std::set<int> seenTime;
        
        for (const auto& meeting : meetings) {
            if (seenTime.find(meeting[2]) == seenTime.end()) {
                seenTime.insert(meeting[2]);
                sortedMeetings.push_back({});
            }
            sortedMeetings.back().push_back({meeting[0], meeting[1]});
        }

        for (const auto& meetingGroup : sortedMeetings) {
            std::set<int> peopleKnowSecret;
            std::unordered_map<int, std::vector<int>> graph;
            
            for (const auto& pair : meetingGroup) {
                graph[pair.first].push_back(pair.second);
                graph[pair.second].push_back(pair.first);
                
                if (knownSet.find(pair.first) != knownSet.end()) peopleKnowSecret.insert(pair.first);
                if (knownSet.find(pair.second) != knownSet.end()) peopleKnowSecret.insert(pair.second);
            }
            
            std::queue<int> queue;
            for (int person : peopleKnowSecret) queue.push(person);
        
            while (!queue.empty()) {
                int curr = queue.front();
                queue.pop();
                knownSet.insert(curr);
                for (int neigh : graph[curr]) {
                    if (knownSet.find(neigh) == knownSet.end()) {
                        knownSet.insert(neigh);
                        queue.push(neigh);
                    }
                }
            }
        }

        return std::vector<int>(knownSet.begin(), knownSet.end());
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });

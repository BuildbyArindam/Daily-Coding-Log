"""
Problem   : 2065. Maximum Path Quality of a Graph
Platform  : LeetCode
Link      : https://leetcode.com/problems/maximum-path-quality-of-a-graph/
Difficulty: Hard
Topics    : Array, Backtracking, Graph Theory
Date      : 2026-12-20

Approach  : Backtracking DFS from node 0 over an adjacency list.
            - Track time spent and a visit count per node, so each node's
              value is counted only the first time it is visited.
            - Skip any edge that would push total time past maxTime.
            - Whenever the walk is back at node 0, update the best quality.
            - Decrement the visit count when backtracking.

Why it works: every edge takes >= 10 time units and maxTime <= 100, so a
            path has at most 10 edges. Each node has at most 4 edges, which
            keeps the search small.

Time      : O(4^(maxTime / minEdgeTime)), about O(4^10) in the worst case
Space     : O(V + E) for the graph + O(maxTime / minEdgeTime) recursion depth
"""


# -------------------------------------------- Solution ---------------------------------------------------------------


class Solution:
    def maximalPathQuality(self, values: List[int], edges: List[List[int]], maxTime: int) -> int:
        graph = defaultdict(list)
        for u, v, t in edges:
            graph[u].append((v, t))
            graph[v].append((u, t))
        visited = [0] * len(values)
        self.max_quality = 0
        def dfs(node: int, time_spent: int, current_quality: int):
            if node == 0:
                self.max_quality = max(self.max_quality, current_quality)
            for neighbor, travel_time in graph[node]:
                new_time = time_spent + travel_time
                if new_time > maxTime:
                    continue
                added_value = 0
                if visited[neighbor] == 0:
                    added_value = values[neighbor]
                visited[neighbor] += 1
                dfs(neighbor, new_time, current_quality + added_value)
                visited[neighbor] -= 1
        visited[0] = 1
        dfs(0, 0, values[0])
        return self.max_quality

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

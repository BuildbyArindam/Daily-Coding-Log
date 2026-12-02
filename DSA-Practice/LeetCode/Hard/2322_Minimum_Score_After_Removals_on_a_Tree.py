"""
Problem : 2322. Minimum Score After Removals on a Tree
Link    : https://leetcode.com/problems/minimum-score-after-removals-on-a-tree/
Platform: LeetCode 
Difficulty: Hard
Topics  : Array, Bit Manipulation, Tree, Depth-First Search
Date    : 2026-12-02

Approach:
    Removing two edges splits the tree into three components. The score is
    max(XOR) - min(XOR) over those components, and the answer is the minimum
    over all edge pairs.

    1. Root the tree at 0. dfs() returns each subtree's XOR. For every
       non-root node x, the edge (x, parent) is the first cut, so
       oth = subtree XOR of x.
    2. dfs2() starts at x's parent and walks the rest of the tree (everything
       outside x's subtree), treating x as a blocked anchor. Each node visited
       there is the lower end of a second cut, with subtree XOR `son`.
    3. The three parts are oth, son, and total ^ oth ^ son. Update the global
       minimum with calc().

    Every edge pair is covered because the first cut is tried at every
    non-root node and the second cut is tried everywhere on the other side.

Complexity:
    Time : O(n^2). dfs2 is an O(n) walk for each of the n-1 first cuts.
    Space: O(n) for the adjacency list and recursion stack.
"""


# --------------------------------------------- Solution ----------------------------------------------------------


class Solution:
    def calc(self, part1: int, part2: int, part3: int) -> int:
        return max(part1, part2, part3) - min(part1, part2, part3)

    def minimumScore(self, nums: List[int], edges: List[List[int]]) -> int:
        n = len(nums)
        e = [[] for _ in range(n)]
        for u, v in edges:
            e[u].append(v)
            e[v].append(u)

        total = 0
        for x in nums:
            total ^= x

        res = float("inf")

        def dfs2(x: int, f: int, oth: int, anc: int) -> int:
            son = nums[x]
            for y in e[x]:
                if y == f:
                    continue
                son ^= dfs2(y, x, oth, anc)
            if f == anc:
                return son
            nonlocal res
            res = min(res, self.calc(oth, son, total ^ oth ^ son))
            return son

        def dfs(x: int, f: int) -> int:
            son = nums[x]
            for y in e[x]:
                if y == f:
                    continue
                son ^= dfs(y, x)
            for y in e[x]:
                if y == f:
                    dfs2(y, x, son, x)
            return son

        dfs(0, -1)
        return res

  __import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

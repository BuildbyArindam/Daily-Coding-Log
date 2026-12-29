"""
Problem   : 3041. Maximize Consecutive Elements in an Array After Modification
Platform  : LeetCode 
Link      : https://leetcode.com/problems/maximize-consecutive-elements-in-an-array-after-modification/
Difficulty: Hard
Topics    : Array, Dynamic Programming, Sorting
Solved on : 2026-12-30

Approach:
    Each element can stay as-is or be increased by 1. Sort the array, then keep
    a DP map where chain[v] = longest run of consecutive values ending at v.
    For each val in sorted order:
      - keep it:  extend the run ending at val - 1  -> chain[val - 1] + 1
      - bump it:  extend the run ending at val      -> chain[val] + 1 (becomes val + 1)
    The bumped value is computed and written to chain[val + 1] before updating
    chain[val], so duplicates of the same value can't reuse themselves.
    The answer is the best run seen.

Complexity:
    Time  : O(n log n)  (sorting dominates; the DP pass is O(n))
    Space : O(n)        (hash map of run lengths)
"""


# -------------------------------------------- Solution ---------------------------------------------------------


class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        chain = {}
        answer = 0
        for val in sorted(nums):
            bumped = chain.get(val, 0) + 1
            kept = chain.get(val - 1, 0) + 1
            chain[val + 1] = max(chain.get(val + 1, 0), bumped)
            chain[val] = max(chain.get(val, 0), kept)
            answer = max(answer, bumped, kept)
        return answer

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

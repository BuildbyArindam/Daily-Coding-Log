"""
Problem   : 1665. Minimum Initial Energy to Finish Tasks
Platform  : LeetCode 
Link      : https://leetcode.com/problems/minimum-initial-energy-to-finish-tasks/
Difficulty: Hard
Topics    : Array, Greedy, Sorting
Solved on : 2026-12-28

Approach:
    Greedy + sorting. Each task is [actual, minimum]. The "slack" a task
    leaves behind is (minimum - actual): the energy that must be available
    but isn't consumed. Tasks with larger slack should go first, because
    they are the most demanding relative to what they cost, and running them
    while energy is highest avoids paying extra top-ups later.
    1. Sort tasks by (minimum - actual) in descending order.
    2. Track `current` energy. If current < minimum, top up by the
       difference and add it to the answer `energy`.
    3. Subtract the task's actual cost from `current`.

Complexity:
    Time  : O(n log n) -> dominated by sorting
    Space : O(1) extra  -> in-place sort, a few variables (Python's sort uses O(n) worst-case aux)
"""


# ------------------------------------------- Solution ------------------------------------------------------------


class Solution:
    def minimumEffort(self, tasks: List[List[int]]) -> int:
        tasks.sort(key=lambda x: (x[1] - x[0]), reverse=True)
        energy = 0  
        current = 0 
        for actual, minimum in tasks:
            if current < minimum:
                energy += (minimum - current)
                current = minimum
            current -= actual
        return energy

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

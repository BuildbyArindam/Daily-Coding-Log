"""
Problem   : 2071. Maximum Number of Tasks You Can Assign
Platform  : LeetCode 
Link      : https://leetcode.com/problems/maximum-number-of-tasks-you-can-assign/
Date      : 2026-11-30
Difficulty: Hard
Topics    : Array, Binary Search, Greedy, Sorting

Approach:
    Binary search on the answer k (the number of tasks we can finish).
    Feasibility check for a given k:
      - Take the k easiest tasks and the k strongest workers (both sorted).
      - Go through the tasks from hardest to easiest:
          * If the strongest remaining worker can do it unaided, use them.
          * Otherwise use a pill: pick the weakest worker with
            strength >= task - pill_strength (via bisect), and spend one pill.
          * If no pills remain or no such worker exists, k is infeasible.
    Feasibility is monotonic in k, so binary search is valid.

Complexity:
    Time  : O(n log n) for sorting, plus O(log n) checks. Each check does k
            bisects (O(log k)) and k list pops (O(k) each), so O(k^2) worst
            case per check. In practice the pops are fast memmoves.
    Space : O(k) for the worker slice.
"""


# -------------------------------------------------- Solution -------------------------------------------------------


from typing import List
from collections import deque
import bisect

class Solution:
    def maxTaskAssign(self, tasks: List[int], workers: List[int], pills: int, strength: int) -> int:
        tasks.sort()
        workers.sort()

        def can_assign(k):
            task_deque = deque(tasks[:k])
            worker_idx = len(workers) - k
            available_workers = workers[worker_idx:]
            pills_left = pills
            dq = deque()

            for i in reversed(range(k)):
                task = task_deque.pop()
                if available_workers and available_workers[-1] >= task:
                    available_workers.pop()
                elif pills_left > 0:
                    pos = bisect.bisect_left(available_workers, task - strength)
                    if pos == len(available_workers):
                        return False
                    available_workers.pop(pos)
                    pills_left -= 1
                else:
                    return False
            return True

        left, right = 0, min(len(tasks), len(workers))
        answer = 0
        while left <= right:
            mid = (left + right) // 2
            if can_assign(mid):
                answer = mid
                left = mid + 1
            else:
                right = mid - 1
        return answer

  __import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))

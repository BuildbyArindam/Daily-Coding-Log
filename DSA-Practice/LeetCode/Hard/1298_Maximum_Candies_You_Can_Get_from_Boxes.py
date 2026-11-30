"""
LeetCode 1298. Maximum Candies You Can Get from Boxes
Link: https://leetcode.com/problems/maximum-candies-you-can-get-from-boxes/
Difficulty: Hard
Topics: Array, BFS, Graph Theory
Date Solved: 2026-11-30

Approach:
    BFS over boxes. A box can be opened if we hold it AND it is either
    initially open or we have its key. The queue holds only boxes that are
    both held and openable. When a box is opened:
      - Add its candies to the total.
      - For each key found, mark it. If we already hold that box and it is
        still closed, it becomes openable, so enqueue it.
      - For each contained box, mark it as held. If it is open or we already
        have its key, enqueue it.
    The visited array ensures each box is processed at most once.

Complexity:
    Time:  O(n + K + C), where K is the total number of keys and C the
           total number of contained boxes. Each box is processed once.
    Space: O(n) for the visited, has_key, and boxes arrays plus the queue.
"""


# --------------------------------------------- Solution ------------------------------------------------------


from typing import List
from collections import deque

class Solution:
    def maxCandies(self, status: List[int], candies: List[int], keys: List[List[int]], containedBoxes: List[List[int]], initialBoxes: List[int]) -> int:
        n = len(status)
        visited = [False] * n
        has_key = [False] * n
        boxes = [False] * n
        queue = deque()
        for box in initialBoxes:
            boxes[box] = True
            if status[box] == 1:
                queue.append(box)
                visited[box] = True
        total_candies = 0
        while queue:
            box = queue.popleft()
            total_candies += candies[box]
            for key in keys[box]:
                has_key[key] = True
                if boxes[key] and not visited[key] and status[key] == 0:
                    queue.append(key)
                    visited[key] = True
                    status[key] = 1  
            for contained in containedBoxes[box]:
                boxes[contained] = True
                if not visited[contained] and (status[contained] == 1 or has_key[contained]):
                    queue.append(contained)
                    visited[contained] = True
                    status[contained] = 1  
        return total_candies

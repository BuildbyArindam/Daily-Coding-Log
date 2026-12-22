"""
Problem   : Calm Stretches in the Mountain Log
Platform  : Unstop 
Link      : https://unstop.com/code/practice/682101
Date      : 2026-12-22
Difficulty: Medium
Topics    : Sliding Window, Monotonic Queue, Two Pointers, Array

Approach  :
    Count subarrays where all station codes are distinct AND
    (max temp - min temp) <= tol. Both conditions are monotone, so a
    valid window stays valid when shrunk from the left. That makes a
    two-pointer window work:
      - Distinctness: a last-seen map pushes `start` past the previous
        occurrence of the current station code.
      - Temperature range: two monotonic deques (max and min) give the
        window's max and min in O(1). `start` advances until
        max - min <= tol.
    For each `end`, every subarray [start..end] is valid, so it adds
    (end - start + 1) to the total. The longest window and its 1-based
    starting index are tracked on the way (strict `>` keeps the earliest).

Output    : total_valid_subarrays  longest_length  longest_start_index (1-based)

Complexity: Time  O(n) - each index enters and leaves each deque once,
                         and `start` only moves forward.
            Space O(n) - deques and the last-seen map.
"""


# ---------------------------------------------- Solution --------------------------------------------------------


import sys

def solve():
    tokens = sys.stdin.buffer.read().split()
    n = int(tokens[0])
    tol = int(tokens[1])
    stations = [int(t) for t in tokens[2:2 + n]]
    temps = [int(t) for t in tokens[2 + n:2 + 2 * n]]
    hi_buf = [0] * n
    lo_buf = [0] * n
    hi_front = hi_back = 0
    lo_front = lo_back = 0
    last_pos = {}
    start = 0
    grand_total = 0
    top_len = 0
    top_begin = 1
    for end in range(n):
        code = stations[end]
        val = temps[end]
        prev = last_pos.get(code, -1)
        if prev >= start:
            start = prev + 1
        last_pos[code] = end
        while hi_back > hi_front and temps[hi_buf[hi_back - 1]] <= val:
            hi_back -= 1
        hi_buf[hi_back] = end
        hi_back += 1
        while lo_back > lo_front and temps[lo_buf[lo_back - 1]] >= val:
            lo_back -= 1
        lo_buf[lo_back] = end
        lo_back += 1
        while True:
            while hi_buf[hi_front] < start:
                hi_front += 1
            while lo_buf[lo_front] < start:
                lo_front += 1
            if temps[hi_buf[hi_front]] - temps[lo_buf[lo_front]] <= tol:
                break
            start += 1
        size = end - start + 1
        grand_total += size
        if size > top_len:
            top_len = size
            top_begin = start + 1
    sys.stdout.write(f"{grand_total} {top_len} {top_begin}\n")

solve()

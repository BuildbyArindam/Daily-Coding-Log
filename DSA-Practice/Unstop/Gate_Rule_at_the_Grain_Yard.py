"""
Problem   : Gate Rule at the Grain Yard
Platform  : Unstop
Link      : https://unstop.com/code/practice/677093
Difficulty: Medium
Topics    : Segment Tree, Hashing, Simulation
Date      : 2026-12-10

Approach
--------
- Build an iterative max segment tree over the free capacity of each silo
  (size padded to a power of two).
- IN  (booking, load): descend from the root to find the leftmost silo whose
  free capacity >= load. Prefer the left child whenever it can fit, otherwise
  go right. If the root max < load, the request is rejected (0). On success,
  subtract the load from that leaf, update ancestors, and store
  booking -> (silo, load) in a hash map.
- OUT (booking): pop the booking from the hash map. If it is missing, print 0.
  Otherwise add the load back to its silo and update the tree.
- A running total of free space is maintained for the final
  "Remaining room" line.

Complexity
----------
Time : O(N + Q log N)  -> O(N) build, O(log N) per event
Space: O(N + Q)        -> segment tree + active bookings map
"""


# ---------------------------------------------- Solution ------------------------------------------------------------------


import sys

def main():
    tokens = sys.stdin.buffer.read().split()
    cursor = 0
    count_silos = int(tokens[cursor]); cursor += 1
    width = 1
    while width < count_silos:
        width <<= 1
    room_tree = [0] * (2 * width)
    for k in range(count_silos):
        room_tree[width + k] = int(tokens[cursor + k])
    cursor += count_silos
    for node in range(width - 1, 0, -1):
        left = room_tree[2 * node]
        right = room_tree[2 * node + 1]
        room_tree[node] = left if left > right else right
    total_free = sum(room_tree[width:width + count_silos])

    def shift_room(leaf_pos, delta):
        pos = width + leaf_pos
        room_tree[pos] += delta
        pos >>= 1
        while pos:
            a = room_tree[pos << 1]
            b = room_tree[(pos << 1) | 1]
            room_tree[pos] = a if a > b else b
            pos >>= 1

    def leftmost_fit(need):
        if room_tree[1] < need:
            return -1
        pos = 1
        while pos < width:
            pos <<= 1
            if room_tree[pos] < need:
                pos |= 1
        return pos - width
    count_events = int(tokens[cursor]); cursor += 1
    active = {}       
    replies = []
    for _ in range(count_events):
        kind = tokens[cursor]
        if kind == b"IN":
            booking = int(tokens[cursor + 1])
            load = int(tokens[cursor + 2])
            cursor += 3
            spot = leftmost_fit(load)
            if spot < 0:
                replies.append("0")
            else:
                shift_room(spot, -load)
                total_free -= load
                active[booking] = (spot, load)
                replies.append(str(spot + 1))
        else:
            booking = int(tokens[cursor + 1])
            cursor += 2
            record = active.pop(booking, None)
            if record is None:
                replies.append("0")
            else:
                spot, load = record
                shift_room(spot, load)
                total_free += load
                replies.append(str(spot + 1))
    replies.append("Remaining room: " + str(total_free))
    sys.stdout.write("\n".join(replies) + "\n")

main()

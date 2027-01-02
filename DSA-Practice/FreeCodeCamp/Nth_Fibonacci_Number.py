"""
Problem   : Nth Fibonacci Number
Platform  : FreeCodeCamp (Daily Coding Challenge)
Link      : https://www.freecodecamp.org/learn/daily-coding-challenge/01-02
Date      : 2027-01-02
Difficulty: Easy
Topics    : Math, Dynamic Programming

Approach  : Fast doubling. The sequence is treated as 1-indexed (F(1) = 0,
            F(2) = 1), so we compute F(n-1) in the 0-indexed sense.
            Walk the bits of n-1 from the most significant to the least,
            keeping the pair (F(k), F(k+1)) and updating it per bit:
              F(2k)   = F(k) * (2*F(k+1) - F(k))
              F(2k+1) = F(k)^2 + F(k+1)^2
            If the bit is 1, shift the pair forward by one:
              (F(2k+1), F(2k+2))

Time      : O(log n) arithmetic operations
Space     : O(log n) for the binary string (O(1) extra otherwise)
"""


# ---------------------------------------- Solution --------------------------------------------------------


def nth_fibonacci(n):
    low, high = 0, 1
    for bit in bin(n - 1)[2:]:
        low, high = low * (2 * high - low), low * low + high * high
        if bit == "1":
            low, high = high, low + high
    n = low
    return n

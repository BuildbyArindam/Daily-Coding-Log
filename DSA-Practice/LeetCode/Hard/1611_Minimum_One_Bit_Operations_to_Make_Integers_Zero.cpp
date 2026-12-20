/*
 * Problem   : 1611. Minimum One Bit Operations to Make Integers Zero
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/minimum-one-bit-operations-to-make-integers-zero/
 * Date      : 2026-12-20
 * Difficulty: Hard
 * Topics    : Math, Bit Manipulation, Dynamic Programming, Recursion, Memoization
 *
 * Approach:
 *   The allowed operations mirror a reflected Gray code sequence, so the
 *   minimum number of operations to reduce n to 0 is the position of n in
 *   that sequence, i.e. the inverse Gray code of n.
 *   Bit i of the answer = XOR of bits i..31 of n.
 *   We scan from the MSB down, keeping a running XOR, and set bit i of the
 *   answer whenever that XOR is 1.
 *
 * Time  : O(log n)  (32 iterations)
 * Space : O(log n)  (32-element bit array; effectively O(1))
 */


// -------------------------------------------- Solution ----------------------------------------------------------------


class Solution {
public:
    int minimumOneBitOperations(int n) {
        vector<int> bits(32,0);
        for(int i = 31; i >= 0; i--){
            if(n & (1 << i)) bits[i] = 1;
        }
        int ret = 0;
        if(bits[31]) ret += (1 << 31);
        for(int i = 30; i >= 0; i--){
            bits[i] ^= bits[i+1];
            if(bits[i]) ret += (1 << i);
        }
        return ret;
    }
};

"""
Given a unsigned integer, return the amt of 1 bits in its binary representation

Idea: we have a loop running until n>>i is <= 0: because right operator
halfs the integer, letting us iterate through each bit that is necessary
Then we check whether 1&(n>>i) to figure out if there a 1 digit or not
at the least significant digit

Optimal solution: We do n&(n-1), this is because with -1 this turn the least significant 1 to 0 and everything before it 1, so when we do n&(n-1) we turn every bit to zero below then next least significant 1. The amt of iteration tells us how many ones are in the bits
"""
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0

        while(n != 0):
            
            n = n&(n-1)
            res += 1

        return res
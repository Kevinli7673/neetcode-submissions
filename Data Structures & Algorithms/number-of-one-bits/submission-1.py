"""
Given a unsigned integer, return the amt of 1 bits in its binary representation

Idea: we have a loop running until n>>i is <= 0: because right operator
halfs the integer, letting us iterate through each bit that is necessary
Then we check whether 1&(n>>i) to figure out if there a 1 digit or not
at the least significant digit

Optimal solution: We do n&(n-1), this is because with -1 we borrowing from the least significant bit, which if zero transforms all 0 after it until it reaches another 1. With that it mask all the bits before the next 1. We can continue until n = 0 so we know we have iterated through all 1s
"""
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0

        while(n != 0):
            
            n = n&(n-1)
            res += 1

        return res